from django.contrib.auth.models import User
from django.db.models import Count

from .models import Product, UserActivity


def get_user_favorite_category(user: User):
    """
    Find the category that a user views/buys from most.
    Returns the category_id with most activities.
    """
    if not user or not user.is_authenticated:
        return None
    
    # Get all activities (views, cart adds, purchases) for this user
    activities = UserActivity.objects.filter(user=user).values("product__category").annotate(
        count=Count("id")
    ).order_by("-count").first()
    
    return activities["product__category"] if activities else None


def recommend_by_tags(product: Product, limit: int = 8) -> list[Product]:
    """
    Show products with similar tags on product detail page.
    Example: If user viewing "Blue T-Shirt", show other blue products.
    """
    tags = product.tag_list()
    if not tags:
        # Fallback: show products from same category
        return list(
            Product.objects.filter(category=product.category)
            .exclude(id=product.id)
            .order_by("name")[:limit]
        )
    
    # Find products that share at least one tag
    recommended = []
    for tag in tags:
        products = Product.objects.filter(tags__icontains=tag).exclude(id=product.id)[:limit]
        recommended.extend(products)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_recommended = []
    for p in recommended:
        if p.id not in seen:
            seen.add(p.id)
            unique_recommended.append(p)
    
    return unique_recommended[:limit]


def get_recommendations(user: User | None, limit: int = 8) -> list[Product]:
    """
    Main recommendation function.
    
    If user is logged in and has activity:
      - Show products from their favorite category
    
    Otherwise:
      - Show popular products (most viewed/purchased)
    """
    if user and user.is_authenticated:
        favorite_category = get_user_favorite_category(user)
        
        if favorite_category:
            # Show products from user's favorite category
            recommended = list(
                Product.objects.filter(category_id=favorite_category)
                .order_by("name")[:limit]
            )
            if recommended:
                return recommended
    
    # Fallback: Get popular products by activity count
    return list(
        Product.objects.annotate(
            popularity=Count("activities")
        ).order_by("-popularity", "name")[:limit]
    )


