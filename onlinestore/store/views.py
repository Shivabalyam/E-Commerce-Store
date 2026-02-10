from __future__ import annotations

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db import transaction
from django.db.models import Q
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import RegisterForm
from .models import Product, UserActivity, Order, Category, OrderItem
from .recommendations import get_recommendations, recommend_by_tags


def _get_cart(request: HttpRequest) -> dict[int, int]:
    """Get cart as dictionary mapping product_id to quantity"""
    raw = request.session.get("cart", {})
    
    # Normalize to int keys dict
    if isinstance(raw, dict):
        cart_dict: dict[int, int] = {}
        for k, v in raw.items():
            try:
                pid = int(k)
                qty = int(v)
                if qty > 0:  # Only include items with positive quantity
                    cart_dict[pid] = qty
            except (ValueError, TypeError):
                continue
        return cart_dict

    # Fallback to empty cart for invalid data
    return {}


def _save_cart(request: HttpRequest, cart: dict[int, int]) -> None:
    """Save cart dictionary to session"""
    # Convert keys to strings for JSON serialization compatibility
    serializable_cart = {str(k): int(v) for k, v in cart.items() if v > 0}
    request.session["cart"] = serializable_cart
    request.session.modified = True


def home(request: HttpRequest) -> HttpResponse:
    products_qs = Product.objects.all().order_by("name")

    q = request.GET.get("q", "").strip()
    if q:
        products_qs = products_qs.filter(Q(name__icontains=q) | Q(description__icontains=q))

    category_id = request.GET.get("category")
    selected_category: Category | None = None
    if category_id and category_id.isdigit():
        selected_category = Category.objects.filter(id=int(category_id)).first()
        if selected_category:
            products_qs = products_qs.filter(category=selected_category)

    recommended = get_recommendations(request.user if request.user.is_authenticated else None)
    context = {
        "products": products_qs,
        "recommended": recommended,
        "selected_category": selected_category,
        "q": q,
    }
    return render(request, "store/home.html", context)


def product_detail(request: HttpRequest, id: int) -> HttpResponse:
    product = get_object_or_404(Product, id=id)
    if request.user.is_authenticated:
        try:
            UserActivity.objects.create(user=request.user, product=product, action=UserActivity.ACTION_VIEW)
        except Exception:
            # Silently fail if activity creation fails (e.g., database issue)
            pass
    similar = recommend_by_tags(product)
    return render(request, "store/product_detail.html", {"product": product, "recommended": similar})


@require_http_methods(["POST"])
def add_to_cart(request: HttpRequest, id: int) -> HttpResponse:
    product = get_object_or_404(Product, id=id)
    cart = _get_cart(request)
    product_id = product.id
    # Increment quantity if product already in cart, otherwise set to 1
    cart[product_id] = cart.get(product_id, 0) + 1
    _save_cart(request, cart)
    if request.user.is_authenticated:
        try:
            UserActivity.objects.create(user=request.user, product=product, action=UserActivity.ACTION_CART)
        except Exception:
            # Silently fail if activity creation fails (e.g., database issue)
            pass
    # If AJAX, return JSON with updated quantity and totals
    is_ajax = request.headers.get("x-requested-with") == "XMLHttpRequest"
    if is_ajax:
        # compute item total and cart total
        qty = cart.get(product_id, 0)
        item_total = product.price * qty
        products = Product.objects.filter(id__in=list(cart.keys()))
        cart_total = sum(p.price * cart.get(p.id, 0) for p in products)
        return JsonResponse({
            "product_id": product_id,
            "quantity": qty,
            "item_total": item_total,
            "cart_total": cart_total,
        })

    messages.success(request, f"Added {product.name} to cart")
    return redirect("cart")


@require_http_methods(["POST"])
def remove_from_cart(request: HttpRequest, id: int) -> HttpResponse:
    """Decrease quantity by 1 but never below 0. For full removal use `delete_from_cart`."""
    cart = _get_cart(request)
    if id in cart and cart[id] > 1:
        cart[id] -= 1
    _save_cart(request, cart)

    is_ajax = request.headers.get("x-requested-with") == "XMLHttpRequest"
    if is_ajax:
        product = get_object_or_404(Product, id=id)
        qty = cart.get(id, 0)
        item_total = product.price * qty if qty > 0 else 0
        products = Product.objects.filter(id__in=list(cart.keys()))
        cart_total = sum(p.price * cart.get(p.id, 0) for p in products)
        return JsonResponse({
            "product_id": id,
            "quantity": qty,
            "item_total": item_total,
            "cart_total": cart_total,
        })

    messages.success(request, "Item quantity decreased")
    return redirect("cart")


@require_http_methods(["POST"])
def delete_from_cart(request: HttpRequest, id: int) -> HttpResponse:
    """Remove item from cart entirely."""
    cart = _get_cart(request)
    if id in cart:
        del cart[id]
    _save_cart(request, cart)

    is_ajax = request.headers.get("x-requested-with") == "XMLHttpRequest"
    if is_ajax:
        products = Product.objects.filter(id__in=list(cart.keys()))
        cart_total = sum(p.price * cart.get(p.id, 0) for p in products)
        return JsonResponse({
            "product_id": id,
            "quantity": 0,
            "item_total": 0,
            "cart_total": cart_total,
        })

    messages.success(request, "Item removed from cart")
    return redirect("cart")


def cart_view(request: HttpRequest) -> HttpResponse:
    cart = _get_cart(request)
    if not cart:
        return render(request, "store/cart.html", {"cart_items": [], "total": 0})
    
    # Get products with quantities
    product_ids = list(cart.keys())
    products = Product.objects.filter(id__in=product_ids)
    product_dict = {p.id: p for p in products}
    
    # Build cart items with quantities
    cart_items = []
    total = 0
    for product_id, quantity in cart.items():
        if product_id in product_dict:
            product = product_dict[product_id]
            item_total = product.price * quantity
            total += item_total
            cart_items.append({
                "product": product,
                "quantity": quantity,
                "item_total": item_total,
            })
    
    return render(request, "store/cart.html", {"cart_items": cart_items, "total": total})


@login_required
@require_http_methods(["POST"])
@transaction.atomic
def checkout(request: HttpRequest) -> HttpResponse:
    cart = _get_cart(request)
    if not cart:
        messages.info(request, "Your cart is empty")
        return redirect("home")
    
    # Get products and validate
    product_ids = list(cart.keys())
    products = Product.objects.filter(id__in=product_ids)
    product_dict = {p.id: p for p in products}
    
    order_total = 0.0
    activities_to_create = []
    order_items = []
    
    # Calculate total and prepare data
    for product_id, quantity in cart.items():
        if product_id not in product_dict or quantity <= 0:
            continue
        
        product = product_dict[product_id]
        item_total = product.price * quantity
        order_total += item_total
        
        order_items.append({
            'product': product,
            'quantity': quantity,
            'price': product.price
        })
        
        activities_to_create.append(
            UserActivity(
                user=request.user,
                product=product,
                action=UserActivity.ACTION_PURCHASE
            )
        )
    
    if not order_total or order_total == 0:
        messages.error(request, "Your cart is invalid. Please try again.")
        return redirect("cart")
    
    try:
        # Create order with calculated total
        order = Order.objects.create(user=request.user, total=order_total)
        
        # Create OrderItem entries
        for item_data in order_items:
            OrderItem.objects.create(
                order=order,
                product=item_data['product'],
                quantity=item_data['quantity'],
                price=item_data['price']
            )
        
        # Bulk create UserActivity records
        if activities_to_create:
            UserActivity.objects.bulk_create(activities_to_create, ignore_conflicts=True)
        
        # Clear cart after successful order
        _save_cart(request, {})
        
        return redirect("order_success", order_id=order.id)
    
    except Exception as e:
        messages.error(request, f"An error occurred while processing your order. Please try again.")
        return redirect("cart")


def login_view(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render(request, "store/login.html", {"form": form})


def logout_view(request: HttpRequest) -> HttpResponse:
    logout(request)
    return redirect("home")


def register_view(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            raw_password = form.cleaned_data.get("password1")
            authenticated = authenticate(username=user.username, password=raw_password)
            if authenticated is not None:
                login(request, authenticated)
                return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "store/register.html", {"form": form})


def order_success(request: HttpRequest, order_id: int) -> HttpResponse:
    """Display order success page with order details"""
    if not request.user.is_authenticated:
        messages.info(request, "Please login to view your orders")
        return redirect("login")
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Get order items with quantities
    order_items = order.items.all()
    
    context = {
        "order": order,
        "order_items": order_items,
        "total": order.total,
    }
    return render(request, "store/order_success.html", context)


