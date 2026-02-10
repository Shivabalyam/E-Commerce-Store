# Online Store - Technical Architecture & Data Flow

---

## Table of Contents
1. [System Architecture](#system-architecture)
2. [Data Flow Diagrams](#data-flow-diagrams)
3. [Request-Response Lifecycle](#request-response-lifecycle)
4. [Session Management](#session-management)
5. [Database Schema](#database-schema)
6. [Authentication Flow](#authentication-flow)
7. [Shopping Cart Mechanism](#shopping-cart-mechanism)
8. [Checkout Process](#checkout-process)
9. [Recommendation Algorithm](#recommendation-algorithm)
10. [Admin Dashboard Flow](#admin-dashboard-flow)

---

## System Architecture

### Layered Architecture

```
┌─────────────────────────────────────────────────┐
│           Presentation Layer                    │
│  (HTML Templates, Bootstrap 5, JavaScript AJAX) │
│  (base.html, home.html, product_detail.html...) │
└──────────────────┬──────────────────────────────┘
                   │
                   ↓ HTTP Requests/Responses
┌──────────────────┴──────────────────────────────┐
│           Business Logic Layer                  │
│  (Django Views, Form Processing)                │
│  (views.py: home, product_detail, checkout...)  │
└──────────────────┬──────────────────────────────┘
                   │
                   ↓ ORM Queries
┌──────────────────┴──────────────────────────────┐
│           Data Access Layer                     │
│  (Django ORM, Models)                           │
│  (models.py: Category, Product, Order...)       │
└──────────────────┬──────────────────────────────┘
                   │
                   ↓ SQL Queries
┌──────────────────┴──────────────────────────────┐
│           Database Layer                        │
│  (SQLite3 Database)                             │
│  (db.sqlite3)                                   │
└──────────────────────────────────────────────────┘
```

### Component Diagram

```
┌────────────────────────────────────────────────────────────┐
│                    User Browser                            │
│  ┌──────────────────────────────────────────────────┐    │
│  │  HTML/CSS/JavaScript                            │    │
│  │  Bootstrap 5 Components                         │    │
│  └──────────────────────────────────────────────────┘    │
└────────────────┬──────────────────────────────────────────┘
                 │ HTTP/HTTPS
┌────────────────┴──────────────────────────────────────────┐
│                 Django Application                        │
│  ┌─────────────────────────────────────────────────┐    │
│  │ URLs (urls.py)                                 │    │
│  │ ├─ /admin/ → Admin Interface                   │    │
│  │ ├─ / → home view                               │    │
│  │ ├─ /product/{id}/ → product_detail view        │    │
│  │ ├─ /cart/ → cart_view                          │    │
│  │ └─ ... (11 routes total)                       │    │
│  └─────────────────────────────────────────────────┘    │
│                                                          │
│  ┌─────────────────────────────────────────────────┐    │
│  │ Views (views.py)                               │    │
│  │ ├─ home()                                       │    │
│  │ ├─ product_detail()                            │    │
│  │ ├─ add_to_cart()                               │    │
│  │ ├─ checkout()                                  │    │
│  │ └─ ... (11 views total)                        │    │
│  └─────────────────────────────────────────────────┘    │
│                                                          │
│  ┌─────────────────────────────────────────────────┐    │
│  │ Templates (templates/store/)                    │    │
│  │ ├─ base.html (shared navbar/layout)            │    │
│  │ ├─ home.html                                    │    │
│  │ ├─ product_detail.html                         │    │
│  │ ├─ cart.html                                    │    │
│  │ ├─ order_success.html                          │    │
│  │ └─ ... (8 templates)                           │    │
│  └─────────────────────────────────────────────────┘    │
│                                                          │
│  ┌─────────────────────────────────────────────────┐    │
│  │ Models (models.py)                             │    │
│  │ ├─ Category                                     │    │
│  │ ├─ Product                                      │    │
│  │ ├─ Order                                        │    │
│  │ ├─ OrderItem                                    │    │
│  │ └─ UserActivity                                │    │
│  └─────────────────────────────────────────────────┘    │
└────────────────┬──────────────────────────────────────────┘
                 │ SQL Queries
┌────────────────┴──────────────────────────────────────────┐
│                 SQLite3 Database                         │
│  ├─ auth_user (Django built-in)                         │
│  ├─ store_category                                       │
│  ├─ store_product                                        │
│  ├─ store_order                                          │
│  ├─ store_orderitem                                      │
│  ├─ store_useractivity                                   │
│  └─ ... (+ session, auth, content type tables)          │
└────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagrams

### Flow 1: User Browsing Products

```
User Opens Browser
        ↓
  GET /
        ↓
  URLs Router
        ↓
  home() View
        ↓
  ┌─────────────────────────┐
  │ 1. Product.objects.all() │
  │ 2. Filter (category/search)│
  │ 3. get_recommendations() │
  │ 4. Load categories       │
  └─────────────────────────┘
        ↓
  Database Queries
        ↓
  ┌──────────────────────────┐
  │ SELECT * FROM store_product │
  │ WHERE category_id = ? OR │
  │ name ILIKE ?             │
  │                          │
  │ SELECT * FROM store_category │
  │ SELECT * FROM store_product │
  │ WHERE popularity > 0     │
  └──────────────────────────┘
        ↓
  Query Results
        ↓
  Build Context
  {
    'products': [...],
    'recommended': [...],
    'categories': [...],
    'selected_category': Category or None,
    'q': query or ''
  }
        ↓
  Render Template
  (home.html with context)
        ↓
  HTML Response
        ↓
  Browser Displays Page
```

### Flow 2: Adding Item to Cart

```
User Clicks "Add to Cart"
        ↓
  POST /add_to_cart/{id}/
        ↓
  URLs Router
        ↓
  add_to_cart(request, id) View
        ↓
  Get Product from DB
  (Product.objects.get(id=id))
        ↓
  _get_cart(request)
  Retrieve session["cart"]
        ↓
  Update Cart
  cart[product_id] += 1
        ↓
  _save_cart(request, cart)
  Save to session["cart"]
        ↓
  Create UserActivity (if authenticated)
  UserActivity.objects.create(
    user=request.user,
    product=product,
    action="cart"
  )
        ↓
  Check if AJAX?
  ├─ YES: Return JSON
  │  {
  │    "product_id": 42,
  │    "quantity": 1,
  │    "item_total": 9999,
  │    "cart_total": 24999
  │  }
  │  → JavaScript updates page
  │
  └─ NO: Redirect to /cart/
     Display success message
```

### Flow 3: Checkout Process

```
User Clicks "Proceed to Checkout"
        ↓
  POST /checkout/
        ↓
  Check Authentication
  @login_required decorator
  ├─ NOT Authenticated: Redirect to login
  └─ Authenticated: Continue
        ↓
  Start Transaction
  @transaction.atomic
        ↓
  _get_cart(request)
  Load session cart
        ↓
  Fetch Products
  Product.objects.filter(id__in=cart.keys())
        ↓
  Validate
  ├─ Cart empty?
  │  └─ Error: redirect to home
  ├─ Products exist?
  │  └─ If not: warn user
  └─ Quantities valid?
     └─ If not: error
        ↓
  Calculate Total
  FOR each product_id, quantity in cart:
    item_total = product.price × quantity
    order_total += item_total
        ↓
  Create Order
  order = Order.objects.create(
    user=request.user,
    total=order_total
  )
        ↓
  Create OrderItems
  FOR each product in cart:
    OrderItem.objects.create(
      order=order,
      product=product,
      quantity=quantity,
      price=product.price  # snapshot
    )
        ↓
  Create UserActivities
  UserActivity.objects.bulk_create([
    UserActivity(user=user, product=p, action="purchase")
    for p in products
  ])
        ↓
  Clear Cart
  _save_cart(request, {})
        ↓
  Commit Transaction (if all success)
  OR Rollback (if any error)
        ↓
  Redirect to Order Receipt
  GET /order/{order_id}/
        ↓
  Display Order Summary
```

---

## Request-Response Lifecycle

### Generic Request Flow

```
1. CLIENT REQUEST
   User's browser sends HTTP request
   GET /product/42/
   
2. DJANGO URL DISPATCHER
   onlinestore/urls.py
   └─ path("", include("store.urls"))
      store/urls.py
      └─ path("product/<int:id>/", views.product_detail)
   
3. VIEW FUNCTION
   store/views.py → product_detail(request, id=42)
   
   def product_detail(request, id):
       product = Product.objects.get(id=id)  # Query DB
       similar = recommend_by_tags(product)  # Compute
       return render(request, template, context)
   
4. TEMPLATE RENDERING
   store/templates/store/product_detail.html
   Uses Jinja2 template engine:
   - {{ product.name }}
   - {% if product.image %}
   - {% for item in recommended %}
   
5. CONTEXT PROCESSOR
   Before rendering, context_processors.py adds:
   context['categories'] = Category.objects.all()
   
6. RESPONSE
   Rendered HTML sent to browser
   HTTP/1.1 200 OK
   Content-Type: text/html
   
   [HTML content]
   
7. BROWSER RENDERING
   JavaScript (AJAX), CSS (Bootstrap), images load
```

---

## Session Management

### How Sessions Work

```
┌─────────────────────────────────────────────┐
│ User Logs In (POST /login/)                 │
└──────────────────┬──────────────────────────┘
                   ↓
         Django authenticates user
                   ↓
      login(request, user) called
                   ↓
    Creates session with unique ID
                   ↓
    Stores in database:
    ┌────────────────────────────────┐
    │ django_session table            │
    ├─────────────────────────────────┤
    │ session_key | session_data      │
    │ "a1b2c3..." | "_auth_user_id"  │
    │             | username='john'  │
    │             | ...              │
    └────────────────────────────────┘
                   ↓
    Sets HTTP Cookie in response:
    Set-Cookie: sessionid=a1b2c3...; 
                HttpOnly; 
                Secure (production)
                Path=/;
                Expires=...
                   ↓
    Browser stores cookie
                   ↓
┌─────────────────────────────────────────────┐
│ User Makes Next Request (GET /cart/)        │
└──────────────────┬──────────────────────────┘
                   ↓
    Browser sends cookie:
    Cookie: sessionid=a1b2c3...
                   ↓
    Django middleware:
    request.session['_auth_user_id'] = 5
    request.user = User.objects.get(id=5)
                   ↓
    View can access:
    - request.user (authenticated user)
    - request.session (session data)
    - request.session['cart'] (our cart!)
```

### Cart Storage in Session

```
Session Storage Format:

request.session['cart'] = {
  "42": 1,    # Product ID 42: quantity 1
  "18": 2,    # Product ID 18: quantity 2
  "99": 1     # Product ID 99: quantity 1
}

When saved to database:
django_session table:
┌───────────────────────────────────┐
│ session_key: "a1b2c3d4e5f6..."   │
│ session_data: (JSON encoded)      │
│ {                                 │
│   "_auth_user_id": "5",          │
│   "cart": {                       │
│     "42": 1,                      │
│     "18": 2                       │
│   }                               │
│ }                                 │
│ expire_date: 2025-12-01 10:00    │
└───────────────────────────────────┘

When retrieved:
request.session['cart']  →  {'42': 1, '18': 2}
```

---

## Database Schema

### Entity Relationship Diagram

```
                    ┌──────────────────┐
                    │    auth_user     │
                    │ (Django built-in)│
                    │──────────────────│
                    │ id (PK)          │
                    │ username         │
                    │ password_hash    │
                    │ email            │
                    │ is_staff         │
                    │ is_superuser     │
                    │ is_active        │
                    └────────┬─────────┘
                             │
                    ┌────────┴────────┐
                    │                 │
                    ↓                 ↓
        ┌──────────────────┐  ┌──────────────────┐
        │      Order       │  │   UserActivity   │
        │──────────────────│  │──────────────────│
        │ id (PK)          │  │ id (PK)          │
        │ user_id (FK) ────┼──→ user_id (FK) ──┐
        │ total            │  │ product_id (FK) │ 
        │ created_at       │  │ action           │ 
        └────────┬─────────┘  │ timestamp        │
                 │            └──────────────────┘
        ┌────────┴──────────┐
        │                   │
        ↓                   ↓
┌──────────────────┐    ┌─────────────────┐
│   OrderItem      │    │   Category      │
│──────────────────│    │─────────────────│
│ id (PK)          │    │ id (PK)         │
│ order_id (FK) ──┼────│ name (unique)   │
│ product_id (FK) │    │ (indexed)       │
│ quantity         │    └────────┬────────┘
│ price            │             │
└────────┬─────────┘             │
         │                       │
         └───────────┬───────────┘
                     │
                     ↓
            ┌─────────────────┐
            │    Product      │
            │─────────────────│
            │ id (PK)         │
            │ name            │
            │ description     │
            │ price           │
            │ category_id (FK)
            │ tags            │
            │ image           │
            └─────────────────┘
```

### Table Details

**auth_user** (Django built-in)
```
id | username | password | email | is_staff | is_superuser | ...
1  | shiva    | pbkdf... | s@... | 1        | 1            | ...
2  | alice    | pbkdf... | a@... | 0        | 0            | ...
3  | bob      | pbkdf... | b@... | 0        | 0            | ...
```

**store_category**
```
id | name
1  | Electronics
2  | Books
3  | Clothing
...
```

**store_product**
```
id  | name              | price  | category_id | tags              | image
42  | iPhone 15 Pro     | 99999  | 1           | smartphone,apple  | ip...
18  | Python Crash     | 799    | 2           | python,book       | py...
```

**store_order**
```
id | user_id | total      | created_at
1  | 2       | 101999.00  | 2025-11-15 19:21:55
2  | 3       | 5999.00    | 2025-11-15 20:00:00
```

**store_orderitem**
```
id | order_id | product_id | quantity | price
101| 1        | 42         | 1        | 99999.00
102| 1        | 18         | 2        | 799.00
```

**store_useractivity**
```
id  | user_id | product_id | action    | timestamp
1   | 2       | 42         | view      | 2025-11-15 19:20:00
2   | 2       | 42         | cart      | 2025-11-15 19:21:00
3   | 2       | 42         | purchase  | 2025-11-15 19:21:55
```

---

## Authentication Flow

### Registration Process

```
Step 1: User fills registration form
┌──────────────────────────┐
│ Username: john_doe       │
│ Email: john@example.com  │
│ Password: MyPass123!     │
│ Confirm:  MyPass123!     │
└──────────────────────────┘

         ↓ POST /register/

Step 2: Form Validation
┌─────────────────────────────────────┐
│ RegisterForm.is_valid()             │
│ ├─ Username unique? Check DB        │
│ ├─ Email valid? Regex check         │
│ ├─ Passwords match? Compare         │
│ ├─ Min 8 chars? Yes                 │
│ ├─ Not similar to username? Yes     │
│ └─ Not in common passwords? Yes     │
└─────────────────────────────────────┘

         ↓ All valid

Step 3: Create User
┌───────────────────────────────┐
│ User.objects.create_user(     │
│   username='john_doe',        │
│   email='john@example.com',   │
│   password='MyPass123!'       │
│ )                             │
└───────────────────────────────┘
Django hashes: MyPass123! → pbkdf2_sha256$...
Stored in DB: pbkdf2_sha256$...

         ↓

Step 4: Auto-login
┌──────────────────────────┐
│ user = form.save()       │
│ login(request, user)     │
│ session created          │
└──────────────────────────┘

         ↓

Step 5: Redirect
redirect("home")  → GET /
Navbar now shows: Logout, User Avatar
```

### Login Process

```
Step 1: User visits /login/

        ↓

Step 2: Enter credentials
┌──────────────────────┐
│ Username: john_doe   │
│ Password: MyPass123! │
└──────────────────────┘

        ↓ POST /login/

Step 3: Authenticate
┌───────────────────────────────────┐
│ user = authenticate(              │
│   username='john_doe',            │
│   password='MyPass123!'           │
│ )                                 │
│                                   │
│ Process:                          │
│ 1. Fetch user from DB             │
│ 2. Hash submitted password        │
│ 3. Compare with stored hash       │
│ 4. If match: return user          │
│    Else: return None              │
└───────────────────────────────────┘

        ↓ Match found

Step 4: Create Session
┌─────────────────────────────┐
│ login(request, user)        │
│ Creates session:            │
│ request.session['_auth_user_id'] = 5
│ Sets cookie                 │
└─────────────────────────────┘

        ↓

Step 5: Success
Redirect to home
Navbar shows username + logout option
```

---

## Shopping Cart Mechanism

### Cart Data Structure

```
In Memory (Django Dictionary):
cart = {
  42: 1,    # Product 42, qty 1
  18: 2,    # Product 18, qty 2
}

In Session (Serialized to JSON):
request.session['cart'] = {
  "42": 1,  # Keys must be strings for JSON
  "18": 2,
}

In Database (django_session table):
session_data = {
  "_auth_user_id": "2",
  "cart": {
    "42": 1,
    "18": 2
  }
}
```

### Cart Operations

```
Operation 1: Get Cart
_get_cart(request):
  1. raw = request.session.get("cart", {})
  2. IF not valid dict:
       return {}
  3. Normalize keys to int:
     cart_dict = {int(k): int(v) for k, v in raw.items()}
  4. Filter out zero quantities
  5. return cart_dict

Result: {'42': 1, '18': 2}

─────────────────────────────────────

Operation 2: Save Cart
_save_cart(request, cart):
  1. Convert keys to strings (JSON safe):
     serializable_cart = {str(k): int(v) for k, v in cart.items()}
  2. Save to session:
     request.session['cart'] = serializable_cart
  3. Mark session as modified:
     request.session.modified = True
  4. Django automatically saves to DB on response

Result: session['cart'] = {'42': 1, '18': 2}

─────────────────────────────────────

Operation 3: Add to Cart
add_to_cart(request, product_id):
  cart = _get_cart(request)
  cart[product_id] = cart.get(product_id, 0) + 1
  _save_cart(request, cart)
  
Before: cart = {'42': 1}
Add product 42:
After:  cart = {'42': 2}

─────────────────────────────────────

Operation 4: Remove from Cart (Decrement)
remove_from_cart(request, product_id):
  cart = _get_cart(request)
  IF product_id in cart AND cart[product_id] > 1:
    cart[product_id] -= 1
  _save_cart(request, cart)
  
Before: cart = {'42': 2}
Remove 1 x product 42:
After:  cart = {'42': 1}

─────────────────────────────────────

Operation 5: Delete from Cart (Complete Removal)
delete_from_cart(request, product_id):
  cart = _get_cart(request)
  IF product_id in cart:
    del cart[product_id]
  _save_cart(request, cart)
  
Before: cart = {'42': 2, '18': 1}
Delete product 42:
After:  cart = {'18': 1}
```

---

## Checkout Process (Detailed)

### Database Transaction

```
@transaction.atomic decorator ensures:
ALL operations complete OR ALL rollback

START TRANSACTION
  ├─ Validate user is authenticated
  ├─ Load cart from session
  ├─ Fetch all products from DB
  ├─ Validate products exist
  ├─ Calculate order total
  │  ├─ FOR each product_id, qty in cart:
  │  │  order_total += product.price * qty
  │
  ├─ CREATE Order in DB
  │  INSERT INTO store_order 
  │  (user_id, total, created_at)
  │  VALUES (5, 101999.00, NOW())
  │  → Returns order_id
  │
  ├─ CREATE OrderItems in DB
  │  FOR each product:
  │    INSERT INTO store_orderitem
  │    (order_id, product_id, qty, price)
  │    VALUES (42, 18, 1, 799.00)
  │
  ├─ CREATE UserActivities in DB
  │  bulk_create([
  │    UserActivity(user=5, product=42, action='purchase'),
  │    UserActivity(user=5, product=18, action='purchase'),
  │  ])
  │
  ├─ Clear cart from session
  │  del request.session['cart']
  │
  └─ COMMIT TRANSACTION

ON ERROR:
  ROLLBACK - Undo ALL operations
  No partial orders created
```

### Data Locked During Checkout

```
User clicks Checkout at 2025-11-15 19:21:55

Cart at that moment:
┌──────────────────────────────────┐
│ {"42": 1, "18": 2}               │
│ Product 42: iPhone @ ₹99,999     │
│ Product 18: Python Book @ ₹799   │
│ Total: ₹100,597                  │
└──────────────────────────────────┘

↓ Transaction Lock ↓

Order created with:
- LOCKED prices at time of checkout
- LOCKED quantities at time of checkout

Even if admin changes prices DURING checkout:
Old price preserved in OrderItem.price

Order stored:
┌────────────────────────────────────┐
│ Order ID: 42                       │
│ User: alice (id=2)                │
│ Total: ₹100,597                   │
│ Created: 2025-11-15 19:21:55      │
│                                    │
│ OrderItem 1:                       │
│ - Product: iPhone (was ₹99,999)   │
│ - Quantity: 1                      │
│ - Price: ₹99,999 (LOCKED)         │
│ - Total: ₹99,999                  │
│                                    │
│ OrderItem 2:                       │
│ - Product: Python Book (was ₹799) │
│ - Quantity: 2                      │
│ - Price: ₹799 (LOCKED)            │
│ - Total: ₹1,598                   │
└────────────────────────────────────┘

AFTER: Admin changes iPhone price to ₹89,999
↑ Order NOT affected - price is locked!
```

---

## Recommendation Algorithm

### Algorithm 1: get_recommendations()

```
INPUT: user (User object or None)
OUTPUT: list of up to 8 Product objects

LOGIC:

IF user is NOT authenticated:
  SKIP to FALLBACK

ELSE (user authenticated):
  Call get_user_favorite_category(user)
    ↓
    Query UserActivity table:
    SELECT product__category, COUNT(*) as count
    FROM store_useractivity
    WHERE user_id = {user_id}
    GROUP BY product__category
    ORDER BY count DESC
    LIMIT 1
    ↓
    IF activities exist:
      favorite_category_id = (first result)
      Query products:
      SELECT * FROM store_product
      WHERE category_id = {favorite_category_id}
      ORDER BY name
      LIMIT 8
      ↓
      RETURN these products
    
    ELSE (no activities):
      CONTINUE to FALLBACK

FALLBACK (no personalization):
  Query popular products:
  SELECT id, name, price, ...
  FROM store_product
  LEFT JOIN store_useractivity ON product_id
  GROUP BY store_product.id
  ORDER BY COUNT(useractivity.id) DESC
  LIMIT 8
  ↓
  RETURN these products

RESULT:
[Product(...), Product(...), ...]  (0-8 items)
```

### Algorithm 2: recommend_by_tags()

```
INPUT: product (Product object)
OUTPUT: list of similar products (max 8)

LOGIC:

tags = product.tag_list()
  # Parse "smartphone,apple,5g" → ["smartphone", "apple", "5g"]

IF not tags:
  FALLBACK: Same category products
    SELECT * FROM store_product
    WHERE category_id = {product.category_id}
    AND id != {product.id}
    ORDER BY name
    LIMIT 8

ELSE (has tags):
  recommended = []
  
  FOR each tag in tags:
    Query:
    SELECT * FROM store_product
    WHERE tags LIKE '%{tag}%'
    AND id != {product.id}
    LIMIT 8
    ↓
    Add to recommended list
  
  Remove duplicates (preserve order)
  Return first 8 unique products
```

### Example Recommendation Flow

```
User: alice
Activities:
  - Viewed 5 Electronics products
  - Viewed 2 Books
  - Viewed 1 Furniture

favorite_category_id = 1 (Electronics)

get_recommendations(alice):
  ↓
  favorite_category = get_user_favorite_category(alice)
  → Electronics (id=1) with 5 activities
  ↓
  Product.objects.filter(category_id=1)
  .order_by("name")
  [:8]
  ↓
  Returns: [
    iPhone 15 Pro,
    Galaxy S24,
    Pixel 8,
    OnePlus 12,
    ... (8 max)
  ]

Homepage displays:
┌──────────────────────────────────┐
│ "Recommended For You"            │
│                                  │
│ [iPhone] [Galaxy] [Pixel] ...    │
└──────────────────────────────────┘
```

---

## Admin Dashboard Flow

### Admin Access Control

```
User clicks /admin/ link
        ↓
Django checks: is_staff and is_superuser?
        ├─ YES: Show admin dashboard
        └─ NO: Redirect to login

Authenticated + Staff access:
        ↓
Admin Dashboard displays:
┌─────────────────────────────┐
│ Django Administration       │
│                             │
│ Authentication and         │
│ Authorization:             │
│  ├─ Users                  │
│  ├─ Groups                 │
│                             │
│ Store:                      │
│  ├─ Categories             │
│  ├─ Products               │
│  ├─ Orders                 │
│  ├─ Order Items            │
│  └─ User Activities        │
└─────────────────────────────┘
```

### Admin Operations

```
┌─────────────────────────────────────┐
│ CREATE Product                      │
└──────────────────┬──────────────────┘
                   ↓
    Form submission: POST /admin/store/product/add/
                   ↓
    Django validates input
                   ↓
    INSERT INTO store_product
    (name, description, price, category_id, tags, image)
    VALUES (...)
                   ↓
    SUCCESS: Redirect to product list
    ERROR: Redisplay form with errors

──────────────────────────────────────

┌─────────────────────────────────────┐
│ EDIT Product                        │
└──────────────────┬──────────────────┘
                   ↓
    GET /admin/store/product/{id}/change/
    Load product from DB
    Display in form with current values
                   ↓
    Admin modifies fields
    Submits: POST
                   ↓
    UPDATE store_product
    SET name=?, description=?, ...
    WHERE id = {id}
                   ↓
    SUCCESS: Redirect to product list

──────────────────────────────────────

┌─────────────────────────────────────┐
│ DELETE Product                      │
└──────────────────┬──────────────────┘
                   ↓
    POST /admin/store/product/{id}/delete/
                   ↓
    Confirm deletion
                   ↓
    IF confirmed:
      DELETE FROM store_product
      WHERE id = {id}
                   ↓
      CASCADE: Also delete:
      - store_orderitem (references)
      - store_useractivity (references)
                   ↓
    SUCCESS: Redirect to list

──────────────────────────────────────

┌─────────────────────────────────────┐
│ FILTER & SEARCH                     │
└──────────────────┬──────────────────┘
                   ↓
    Admin selects filter: category=1
    OR searches: name LIKE '%python%'
                   ↓
    Query:
    SELECT * FROM store_product
    WHERE category_id = 1
    AND name ILIKE '%python%'
                   ↓
    Results displayed in list view
```

---

## Performance Optimizations

### Database Indexes

```
Indexed Fields:
- Category.name (unique + db_index=True)
- Product.category (ForeignKey, auto-indexed)
- Product.tags (searched frequently)
- Order.user (ForeignKey, auto-indexed)
- Order.created_at (for date hierarchy)
- UserActivity.user, product, timestamp (FK, auto-indexed)

Why:
- Faster lookups: WHERE category_id = 1
- Faster searches: WHERE name ILIKE 'python%'
- Faster aggregations: GROUP BY category_id
- Faster sorts: ORDER BY created_at
```

### Query Optimization

```
GOOD (Single Query):
cart_items = Product.objects.filter(id__in=[42, 18])
product_dict = {p.id: p for p in cart_items}
# Only 1 query + Python dict lookup

BAD (N+1 Problem):
for product_id in cart:
  product = Product.objects.get(id=product_id)  # N queries!
```

### Session Caching

```
Cart stored in session:
- No database query needed to fetch items
- Only fetches product details when needed
- Session updates batched (modified flag)

Without session (bad):
Every page load → Query database for cart items
Performance degrades as users grow

With session (good):
Cart in memory → Fast
Only periodic DB writes
Scales better
```

---

**End of Technical Documentation**
