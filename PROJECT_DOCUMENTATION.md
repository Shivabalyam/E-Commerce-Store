# Online Store Django Project - Complete Documentation

# Online Store Django Project - Complete Professional Documentation

---

## 1. Project Overview

**Project Name:** Online Store E-Commerce Web Application

**Purpose:**
A full-featured online store for browsing, searching, and purchasing products, with admin management and personalized recommendations.

**Problem Solved:**
Enables small businesses or individuals to sell products online, manage inventory, and track user activity, all in a secure, scalable, and user-friendly platform.

**Target Users:**
- Customers seeking to buy products online
- Store administrators managing products, orders, and users

**High-Level Description:**
- Customers can browse, search, filter, and purchase products
- Shopping cart and secure checkout
- Personalized recommendations
- Admin dashboard for full management

**Tech Stack:**
- Django 4.2.26 (Python 3.9+)
- SQLite3 (development DB)
- Bootstrap 5.3.2, HTML5, CSS3, JavaScript (AJAX)
- Django ORM, sessions, authentication
- No DRF, Celery, Redis, or PostgreSQL present

---

## 2. Django Project Architecture

**Root Structure:**
```
DjangoProject/
├─ onlinestore/
│  ├─ manage.py
│  ├─ db.sqlite3
│  ├─ onlinestore/
│  │  ├─ settings.py
│  │  ├─ urls.py
│  │  ├─ wsgi.py
│  │  ├─ asgi.py
│  │  └─ __init__.py
│  ├─ store/
│  │  ├─ models.py
│  │  ├─ views.py
│  │  ├─ urls.py
│  │  ├─ forms.py
│  │  ├─ admin.py
│  │  ├─ recommendations.py
│  │  ├─ context_processors.py
│  │  ├─ apps.py
│  │  ├─ templates/store/
│  │  │  ├─ base.html
│  │  │  ├─ home.html
│  │  │  ├─ product_detail.html
│  │  │  ├─ cart.html
│  │  │  ├─ login.html
│  │  │  ├─ register.html
│  │  │  ├─ order_success.html
│  │  ├─ migrations/
│  │  │  ├─ 0001_initial.py ...
│  │  ├─ management/commands/seed_demo.py
│  ├─ media/products/ (images)
│  ├─ static/ (CSS/JS)
├─ PROJECT_DOCUMENTATION.md
├─ TECHNICAL_ARCHITECTURE.md
├─ USER_AND_ADMIN_GUIDES.md
├─ PROJECT_REPORT.md
```

**Installed Apps:**
- store (custom app)
- django.contrib.admin
- django.contrib.auth
- django.contrib.contenttypes
- django.contrib.sessions
- django.contrib.messages
- django.contrib.staticfiles

**App Breakdown:**
- **store:** Handles all business logic, models, views, forms, admin, recommendations, templates
- **onlinestore:** Project configuration, settings, root URLs, WSGI/ASGI

**App Communication:**
- Views in `store` app use models, forms, templates
- URLs in `onlinestore/urls.py` route to `store.urls`
- Context processors inject global data into templates

**MVT Structure:**
- **Models:** store/models.py
- **Views:** store/views.py
- **Templates:** store/templates/store/

**Settings Structure:**
- `settings.py`: Configures apps, middleware, templates, static/media, database
- Static files: `/static/`
- Media files: `/media/products/`
- Templates: `/store/templates/store/`

---

## 3. File-by-File Documentation

### Project Files

#### manage.py
- **Purpose:** Django CLI entry point
- **Contains:** Main script to run/manage project
- **Role:** Used for migrations, running server, commands
- **Connections:** Loads settings from `onlinestore.settings`

#### onlinestore/settings.py
- **Purpose:** Project configuration
- **Contains:** Installed apps, middleware, DB, static/media, templates
- **Role:** Central config for Django
- **Connections:** Used by all Django components

#### onlinestore/urls.py
- **Purpose:** Root URL dispatcher
- **Contains:** URL patterns, includes `store.urls`, admin site
- **Role:** Routes requests to correct app/view
- **Connections:** Includes `store.urls`, admin

#### onlinestore/wsgi.py & asgi.py
- **Purpose:** Entry points for WSGI/ASGI servers
- **Contains:** Application objects
- **Role:** Used for deployment
- **Connections:** Loads settings

#### store/models.py
- **Purpose:** Database models
- **Contains:** Category, Product, Order, OrderItem, UserActivity
- **Role:** Defines DB schema
- **Connections:** Used by views, admin, forms

#### store/views.py
- **Purpose:** Business logic for requests
- **Contains:** 11 views (home, product, cart, checkout, auth, etc.)
- **Role:** Handles user actions, renders templates
- **Connections:** Uses models, forms, templates

#### store/urls.py
- **Purpose:** App-level URL dispatcher
- **Contains:** URL patterns for store views
- **Role:** Maps URLs to views
- **Connections:** Included in root urls.py

#### store/forms.py
- **Purpose:** User registration form
- **Contains:** RegisterForm
- **Role:** Handles user signup
- **Connections:** Used in views/templates

#### store/admin.py
- **Purpose:** Admin interface config
- **Contains:** Model registrations, custom admin classes
- **Role:** Enables admin CRUD
- **Connections:** Used by Django admin

#### store/recommendations.py
- **Purpose:** Recommendation logic
- **Contains:** Functions for personalized/popular/similar products
- **Role:** Suggests products to users
- **Connections:** Used in views/templates

#### store/context_processors.py
- **Purpose:** Injects global context (categories)
- **Contains:** categories context processor
- **Role:** Makes categories available in all templates
- **Connections:** Used in settings.py

#### store/apps.py
- **Purpose:** App config
- **Contains:** StoreConfig
- **Role:** Registers app
- **Connections:** Used in settings.py

#### store/management/commands/seed_demo.py
- **Purpose:** Seeds demo data
- **Contains:** Command to create admin, categories, products
- **Role:** Quick setup for testing/demo
- **Connections:** Used via manage.py

#### store/migrations/
- **Purpose:** DB schema evolution
- **Contains:** Migration files
- **Role:** Tracks changes to models
- **Connections:** Used by Django ORM

#### store/templates/store/
- **Purpose:** HTML templates
- **Contains:** base.html, home.html, product_detail.html, cart.html, login.html, register.html, order_success.html
- **Role:** Renders UI
- **Connections:** Used by views

#### media/products/
- **Purpose:** Product images
- **Role:** Displayed in templates
- **Connections:** Uploaded via admin

#### static/
- **Purpose:** CSS/JS files
- **Role:** Styles and scripts for frontend
- **Connections:** Used in templates

#### Documentation Files
- **PROJECT_DOCUMENTATION.md:** Main documentation
- **TECHNICAL_ARCHITECTURE.md:** Architecture diagrams, flows
- **USER_AND_ADMIN_GUIDES.md:** Step-by-step guides
- **PROJECT_REPORT.md:** Submission report
- **RECOMMENDATIONS_EXPLAINED.md/RECOMMENDATIONS_VISUAL.md:** Recommendation logic

---

## 4. Models Documentation (Django ORM)

### Category
- **Purpose:** Product grouping
- **Fields:** name (CharField, unique, indexed)
- **Relationships:** Products (FK)
- **Example Query:** `Category.objects.get(name="Electronics")`

### Product
- **Purpose:** Store product info
- **Fields:** name, description, price (Decimal), category (FK), tags (CharField), image (ImageField)
- **Relationships:** Category (FK)
- **Example Query:** `Product.objects.filter(category=cat)`

### Order
- **Purpose:** Customer order
- **Fields:** user (FK), total (Decimal), created_at (DateTime)
- **Relationships:** OrderItems (FK)
- **Methods:** calculate_total()
- **Example Query:** `Order.objects.filter(user=request.user)`

### OrderItem
- **Purpose:** Line item in order
- **Fields:** order (FK), product (FK), quantity (Integer), price (Decimal)
- **Relationships:** Order (FK), Product (FK)
- **Example Query:** `OrderItem.objects.filter(order=order)`

### UserActivity
- **Purpose:** Track user actions
- **Fields:** user (FK), product (FK), action (choices: view/cart/purchase), timestamp
- **Relationships:** User (FK), Product (FK)
- **Example Query:** `UserActivity.objects.filter(user=request.user)`

---

## 5. Views Documentation

### Function-Based Views (FBV)
- **home:** GET, shows product grid, filters, recommendations
- **product_detail:** GET, shows product info, similar products
- **cart_view:** GET, shows cart contents
- **add_to_cart:** POST, adds product to cart
- **remove_from_cart:** POST, removes product from cart
- **update_cart_quantity:** POST, changes quantity
- **checkout:** POST, places order
- **order_success:** GET, shows receipt
- **login_view:** GET/POST, handles login
- **register_view:** GET/POST, handles registration
- **logout_view:** GET, logs out user

**Logic Walkthrough:**
- Each view checks authentication as needed
- Uses models to fetch/update data
- Renders templates with context
- Handles form validation and errors

**Templates Connected:**
- home.html, product_detail.html, cart.html, order_success.html, login.html, register.html

---

## 6. URLs & Routing

### onlinestore/urls.py
- **Purpose:** Root dispatcher
- **Patterns:** Includes admin, store.urls

### store/urls.py
- **Purpose:** App-level routing
- **Patterns:**
  - "" → home
  - "product/<int:id>/" → product_detail
  - "cart/" → cart_view
  - "add_to_cart/<int:id>/" → add_to_cart
  - "remove_from_cart/<int:id>/" → remove_from_cart
  - "update_cart_quantity/<int:id>/" → update_cart_quantity
  - "checkout/" → checkout
  - "order/<int:id>/" → order_success
  - "login/" → login_view
  - "register/" → register_view
  - "logout/" → logout_view

**No namespaces or path converters beyond <int:id>**

---

## 7. Templates Documentation

### base.html
- **Purpose:** Main layout, navbar, blocks
- **Blocks:** `{% block content %}`
- **Inheritance:** All other templates extend base.html

### home.html
- **Purpose:** Product grid, filters, recommendations
- **Context:** products, categories, recommended_products

### product_detail.html
- **Purpose:** Single product info, similar products
- **Context:** product, similar_products

### cart.html
- **Purpose:** Cart contents, quantity management
- **Context:** cart, products

### login.html/register.html
- **Purpose:** Auth forms
- **Context:** form, errors

### order_success.html
- **Purpose:** Order receipt
- **Context:** order, items

**Forms/Data Rendering:**
- Uses Django form rendering in login/register
- Cart and order tables rendered with context variables

---

## 8. Static Files & Media

- **Static Files:** CSS/JS in `/static/`, loaded via `{% static %}`
- **Media Files:** Product images in `/media/products/`, uploaded via admin
- **Storage Config:** settings.py defines MEDIA_URL, MEDIA_ROOT
- **File Upload Workflow:** Admin uploads images, stored in media folder

---

## 9. Forms

### RegisterForm
- **Purpose:** User registration
- **Fields:** username, email, password, confirm_password
- **Validation:** Password match, username uniqueness
- **Clean Methods:** Custom clean for password
- **Rendering Flow:** Used in register_view, rendered in register.html

---

## 10. Admin Panel Setup

- **Registered Models:** Category, Product, Order, OrderItem, UserActivity
- **Custom Admin Classes:** CategoryAdmin, ProductAdmin, etc.
- **Filters/Search:** By name, category, date
- **List Displays:** Key fields shown in admin tables
- **Custom Actions:** None present

---

## 11. Django REST Framework (DRF)

- **Not present in this project.**

---

## 12. Middleware

- **No custom middleware present.**
- Uses Django defaults (security, session, auth, CSRF, etc.)

---

## 13. Services, Helpers, Utils

### recommendations.py
- **Purpose:** Product recommendation logic
- **Functions:** get_personalized_recommendations, get_popular_products, get_similar_products
- **Logic:** Uses user activity, tags, fallback to popular
- **Usage:** Called in views for homepage/product detail

### context_processors.py
- **Purpose:** Inject categories into all templates
- **Function:** categories(request)
- **Usage:** Used in settings.py

---

## 14. Feature-Wise Documentation

### Product Browsing
- **User Flow:** Homepage → filter/search → product detail
- **Backend Flow:** home view → Product model → home.html
- **Relevant:** Product, Category, home view, home.html

### Shopping Cart
- **User Flow:** Add to cart → view cart → update/remove → checkout
- **Backend Flow:** add_to_cart/remove_from_cart/update_cart_quantity views → session cart → cart.html
- **Relevant:** Product, Order, OrderItem, cart views, cart.html

### Checkout
- **User Flow:** Login → cart → checkout → order receipt
- **Backend Flow:** checkout view → Order/OrderItem models → order_success.html
- **Relevant:** Order, OrderItem, checkout view, order_success.html

### Recommendations
- **User Flow:** Browse → recommendations shown
- **Backend Flow:** recommendations.py → home/product_detail views → templates
- **Relevant:** UserActivity, recommendations.py, home.html, product_detail.html

### Admin Management
- **User Flow:** Login to admin → manage categories/products/orders
- **Backend Flow:** admin.py → Django admin site
- **Relevant:** All models, admin.py

---

## 15. Full Project Flow Examples

### User Registration → Login → Session
- register_view → RegisterForm → User model
- login_view → Django auth → session

### CRUD Object Creation
- Admin adds product/category via admin panel
- Product created in DB, appears on homepage

### Cart & Checkout
- add_to_cart → session cart
- checkout → creates Order/OrderItems
- order_success → shows receipt

### Form Submission
- register_view/login_view → form validation → success/failure

### File Upload
- Admin uploads product image → stored in media/products/

### Authentication & Authorization
- login_view/logout_view → session management
- checkout requires authentication

---

## 16. Libraries & Dependencies

- **Django:** Main framework
- **Bootstrap:** Frontend styling
- **No DRF, Celery, Redis, PostgreSQL, etc.**
- **Why Used:** Django for rapid development, ORM, admin; Bootstrap for UI

---

## 17. Deployment & Configuration

### Running Locally
- `python manage.py runserver`

### Environment Variables
- None required for development

### manage.py Commands
- migrate, makemigrations, seed_demo

### Database Setup
- SQLite3 auto-configured

### Static File Collection
- `python manage.py collectstatic` (for production)

### WSGI/ASGI Setup
- wsgi.py/asgi.py present

### Production Configuration
- Set DEBUG=False, configure allowed hosts, use proper DB

---

# End of Documentation

This document covers every aspect of your Django project in detail, suitable for professional submission and onboarding new developers.
  2. POST: Validate credentials
  3. authenticate(username, password)
  4. login(request, user)  → Creates session
  5. redirect("home")
```

**Session Data Created:**
```python
request.session["_auth_user_id"] = user.id
request.session["_auth_user_backend"] = "..."
```

---

#### Workflow 8: Register
```
1. User clicks "Register"
2. Navigates to /register/
3. Fills form: username, email, password, confirm password
4. Form validation checks:
   - Username unique
   - Email valid
   - Passwords match
   - Passwords meet requirements
5. User account created
6. User auto-logged in
7. Redirected to homepage
```

**Form Validation:**
```python
RegisterForm (extends UserCreationForm):
  - username: unique, required
  - email: optional
  - password1: required, 8+ chars
  - password2: must match password1
  - Additional validators: similarity, common passwords
```

---

### User Role: Authenticated User

#### Workflow 9: Add to Cart (Authenticated)
```
1. User clicks "Add to Cart"
2. Product added to session cart (same as anonymous)
3. UserActivity record created: action="cart"
4. AJAX response (if XMLHttpRequest header present)
5. Page updates without reload
```

**Activity Tracking:**
```python
UserActivity.objects.create(
    user=request.user,
    product=product,
    action=UserActivity.ACTION_CART
)
```

**AJAX Response:**
```json
{
  "product_id": 42,
  "quantity": 1,
  "item_total": 9999.00,
  "cart_total": 24999.00
}
```

---

#### Workflow 10: Manage Cart Quantities
```
1. User clicks "+" button (increase quantity)
   → POST /add_to_cart/{id}/
   → Quantity incremented by 1
   → Cart total updated

2. User clicks "-" button (decrease quantity)
   → POST /remove_from_cart/{id}/
   → Quantity decremented by 1
   → If qty becomes 0, item removed

3. User clicks "Remove" button
   → POST /delete_from_cart/{id}/
   → Item completely removed from cart
```

**Button Logic (JavaScript in cart.html):**
```javascript
// Click handlers:
.btn-increase → fetch(add_to_cart_url, {XMLHttpRequest})
.btn-decrease → fetch(remove_from_cart_url, {XMLHttpRequest})
.btn-delete → fetch(delete_from_cart_url, {XMLHttpRequest})

// On response: Update cart display and totals
```

---

#### Workflow 11: Checkout
```
1. User clicks "Proceed to Checkout"
2. POST /checkout/ (must be logged in)
3. System validates:
   - User authenticated
   - Cart not empty
   - All products still exist
4. Order created with total price
5. OrderItem records created (one per product)
6. UserActivity created: action="purchase"
7. Cart cleared from session
8. User redirected to /order/{order_id}/
```

**Checkout Process:**

```python
checkout() view:
  @login_required  # Check user authenticated
  @transaction.atomic  # All-or-nothing database operation
  
  1. _get_cart(request)
  2. Fetch products from DB
  3. Validate all products exist
  4. Calculate order_total
  5. Order.objects.create(user, total=order_total)
  6. FOR each product in cart:
       OrderItem.objects.create(order, product, qty, price)
  7. UserActivity.objects.bulk_create([purchase activities])
  8. _save_cart(request, {})  # Clear cart
  9. redirect("order_success", order_id=order.id)
```

**Transaction Safety:**
- If any step fails, entire operation rolled back
- Order either completely created or not at all
- No partial/orphaned records

---

#### Workflow 12: View Order Receipt
```
1. User redirected to /order/{order_id}/
2. System fetches Order where user=request.user
3. Retrieves all OrderItems for that order
4. Displays order summary:
   - Order number
   - Items with quantities and prices
   - Grand total
5. "Continue Shopping" button shown
```

**Template:** `order_success.html`

**Data Displayed:**
```
Order Details
┌─────────────────────┬──────────┬────────┬────────┐
│ Product             │ Quantity │ Price  │ Total  │
├─────────────────────┼──────────┼────────┼────────┤
│ iPhone 15 Pro       │ 1        │ 99,999 │ 99,999 │
│ Case                │ 1        │ 1,999  │ 1,999  │
└─────────────────────┴──────────┴────────┴────────┘
Grand Total: ₹101,998
```

---

#### Workflow 13: Personalized Recommendations
```
1. User browses products or makes purchase
2. UserActivity records created
3. On homepage load:
   a. System finds user's favorite category
   b. Counts activities per category
   c. Returns products from favorite category
   d. If no activities, shows popular products
```

**Recommendation Algorithm:**

```python
get_recommendations(user=request.user) function:

1. IF user authenticated:
     activities = UserActivity.objects.filter(user=user)
     .values("product__category").annotate(count=Count("id"))
     .order_by("-count")
     
     IF activities exist:
        favorite_category_id = activities[0]["product__category"]
        return Product.objects.filter(category_id=favorite_category_id)
     
2. FALLBACK: Popular products
   return Product.objects.annotate(popularity=Count("activities"))
                         .order_by("-popularity")
```

**Example:**
```
User alice viewed 3 Electronics products, 1 Book
Favorite category: Electronics (3 activities)
Recommended: All Electronics products

User bob has no activities
Recommended: Products with most views/purchases (popular)
```

---

#### Workflow 14: View Product & See Similar Products
```
1. User navigates to /product/{id}/
2. System loads product
3. Extracts tags from product (e.g., "smartphone,apple,5g")
4. Searches for products with same tags
5. Excludes current product
6. Shows up to 8 similar products
```

**Tag-Based Recommendations:**

```python
recommend_by_tags(product) function:

1. tags = product.tag_list()  # ["smartphone", "apple", "5g"]
2. FOR each tag:
     products = Product.objects.filter(tags__icontains=tag)
                              .exclude(id=product.id)
     add to recommendations
3. Remove duplicates
4. Return first 8 products
```

---

#### Workflow 15: Logout
```
1. User clicks "Logout" in dropdown menu
2. GET /logout/
3. Session deleted from database
4. User redirected to homepage
5. Navbar shows "Login" and "Register" buttons again
```

**Session Cleanup:**
```python
logout_view() function:
  logout(request)  # Removes _auth_user_id from session
  redirect("home")
```

---

## Admin Workflows

### Admin Role: Staff/Superuser

#### Workflow 1: Access Admin Dashboard
```
1. Admin navigates to /admin/
2. System checks if user.is_staff and user.is_superuser
3. Displays admin login form (if not authenticated)
4. On login, shows admin dashboard with registered models
```

**URL:** `/admin/`

**Requirements:**
- User must have `is_staff=True`
- User must have `is_superuser=True`
- User must be authenticated

---

#### Workflow 2: Manage Categories
**Admin Panel Section:** Categories

```
Available Actions:
├── View all categories (list view)
├── Add new category
├── Edit category
└── Delete category
```

**List View Features:**
- Column 1: Category ID
- Column 2: Category Name
- Column 3: Number of products in category
- Search by name
- Sort by name (default)

**Add Category Form:**
```
Name: [__________________________]
✓ Save   ✗ Delete   - Clear
```

**Backend Logic:**
```python
CategoryAdmin ModelAdmin:
  list_display = ("id", "name", "product_count")
  search_fields = ("name",)
  ordering = ("name",)
  
  product_count():
    return obj.products.count()
```

**Example:**
```
ID  Name                    Products
1   Electronics             5
2   Books                   4
3   Clothing                4
...
```

---

#### Workflow 3: Manage Products
**Admin Panel Section:** Products

```
Available Actions:
├── View all products (list view)
├── Add new product
├── Edit product details
├── Upload product image
├── Delete product
└── Bulk actions (delete multiple)
```

**List View Features:**
- Column 1: Product ID
- Column 2: Product Name
- Column 3: Category
- Column 4: Price
- Filter by category (sidebar)
- Search by name and tags

**Add/Edit Product Form:**
```
Name:        [__________________________]
Description: [__________________________
              __________________________]
Price:       [__________________________]
Category:    [Dropdown: Select Category]
Tags:        [audio,speaker,bluetooth___]
Image:       [Choose File] or [Upload]
             
✓ Save   ✗ Delete   - Clear
```

**Backend Logic:**
```python
ProductAdmin ModelAdmin:
  list_display = ("id", "name", "category", "price")
  list_filter = ("category",)
  search_fields = ("name", "tags")
```

**Data Validation:**
- Name: required, max 200 chars
- Description: required, any length
- Price: required, float value
- Category: required, must exist
- Tags: optional, comma-separated
- Image: required, must be valid image file

**Image Handling:**
```
Uploaded to: /media/products/{filename}
Resized to: 600×400 pixels
Format: JPEG/PNG
Max size: Usually 5-10MB (Django default)
```

---

#### Workflow 4: Manage Orders
**Admin Panel Section:** Orders

```
Available Actions:
├── View all orders (list view)
├── View order details
├── Search by customer or order ID
└── Filter by date range
```

**List View Features:**
- Column 1: Order ID
- Column 2: Username
- Column 3: Total Amount (₹)
- Column 4: Creation Date
- Date hierarchy: Year → Month → Day
- Search by order ID or username

**Order Detail View:**
```
Order ID: 42
Customer: john_doe
Order Total: ₹15,999.00
Created: 2025-11-15 19:21:55

Items in this order:
┌────────────────┬────────────┬─────────┐
│ Product        │ Quantity   │ Price   │
├────────────────┼────────────┼─────────┤
│ iPhone 15 Pro  │ 1          │ 99,999  │
│ Phone Case     │ 1          │ 999     │
└────────────────┴────────────┴─────────┘
```

**Backend Logic:**
```python
OrderAdmin ModelAdmin:
  list_display = ("id", "user", "total", "created_at")
  list_filter = ("created_at",)
  date_hierarchy = "created_at"
  search_fields = ("user__username", "id")
  readonly_fields = ("created_at",)
```

**Key Features:**
- `created_at` is read-only (auto-set)
- Can filter by date range
- Shows order total (pre-calculated at checkout)

---

#### Workflow 5: Manage Order Items
**Admin Panel Section:** Order Items

```
Available Actions:
├── View all order items
├── Search by order or product
├── Filter by order date
└── View individual item details
```

**List View:**
- Column 1: Item ID
- Column 2: Order ID (linked)
- Column 3: Product Name (linked)
- Column 4: Quantity
- Column 5: Unit Price (at purchase time)

**Example:**
```
ID   Order  Product           Qty  Price
101  42     iPhone 15 Pro     1    99,999
102  42     Phone Case        1    999
103  43     Python Crash      1    799
```

**Backend Logic:**
```python
OrderItemAdmin ModelAdmin:
  list_display = ("id", "order", "product", "quantity", "price")
  list_filter = ("order__created_at",)
  search_fields = ("order__id", "product__name")
```

**Important:** Price is immutable (reflects purchase price)

---

#### Workflow 6: Monitor User Activities
**Admin Panel Section:** User Activity

```
Available Actions:
├── View all user activities
├── Filter by action type (view/cart/purchase)
├── Filter by date/time
├── Search by username or product name
└── Analyze user behavior
```

**List View:**
- Column 1: Activity ID
- Column 2: Username
- Column 3: Product Name
- Column 4: Action (view/cart/purchase)
- Column 5: Timestamp

**Filters:**
- By action type:
  - View: User viewed product details
  - Cart: User added to cart
  - Purchase: User completed purchase
- By date range

**Example Activities:**
```
ID   User    Product              Action    Timestamp
1    alice   Python Crash         view      2025-11-15 19:21:20
2    alice   Python Crash         cart      2025-11-15 19:21:40
3    alice   Python Crash         purchase  2025-11-15 19:21:55
4    bob     Django for Beginners view      2025-11-15 19:22:10
```

**Backend Logic:**
```python
UserActivityAdmin ModelAdmin:
  list_display = ("id", "user", "product", "action", "timestamp")
  list_filter = ("action", "timestamp")
  search_fields = ("user__username", "product__name")
```

**Analytics Use Cases:**
- Most viewed products
- Conversion rates (views → purchases)
- User behavior patterns
- Popular product categories

---

#### Workflow 7: Seed Demo Data
**Purpose:** Populate database with sample products for testing

**Command:**
```bash
python manage.py seed_demo
```

**Environment Variables:**
```
ADMIN_USERNAME=shiva        # Admin username (default)
ADMIN_PASSWORD=1234         # Admin password (default)
ADMIN_FORCE=1              # Force password update if admin exists
```

**What Gets Created:**

1. **Admin User**
   - Username: shiva (or ADMIN_USERNAME)
   - Password: 1234 (or ADMIN_PASSWORD)
   - is_staff: True
   - is_superuser: True
   - Email: shiva@example.com

2. **10 Categories**
   ```
   Electronics, Books, Clothing, Home & Kitchen, Sports & Outdoors
   Beauty & Personal Care, Toys & Games, Accessories, Furniture
   Garden & Outdoor
   ```

3. **33 Products**
   - 5 Electronics products
   - 4 Books
   - 4 Clothing items
   - 4 Home & Kitchen items
   - 4 Sports & Outdoors items
   - 4 Beauty & Personal Care items
   - 4 Toys & Games items
   - 4 Accessories items
   - 4 Furniture items
   - 4 Garden & Outdoor items

4. **Generated Images**
   - Each product gets an auto-generated placeholder image
   - Stored in `/media/products/`
   - Format: JPEG, 600×400 pixels

**Execution Flow:**
```python
seed_demo command:
  1. Get or create admin user
  2. Create 10 categories
  3. FOR each of 33 products:
       Create category if not exists
       Create product
       Generate and save placeholder image
  4. Print success messages
```

**Example Output:**
```
Seeding demo data...
Created admin user 'shiva' with provided password
Demo data seeding complete.
```

---

## File-by-File Documentation

### Core Configuration Files

#### 1. `onlinestore/settings.py`
**Purpose:** Central configuration for the entire Django project

**Key Settings:**

```python
# Security
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key...")
DEBUG = os.environ.get("DEBUG", "True").lower() == "true"
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")

# Database
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Installed Apps (all Django and custom apps)
INSTALLED_APPS = [
    "django.contrib.admin",      # Admin interface
    "django.contrib.auth",       # User authentication
    "django.contrib.contenttypes",  # Content type framework
    "django.contrib.sessions",   # Session management
    "django.contrib.messages",   # Message framework
    "django.contrib.staticfiles",   # Static file serving
    "store",                     # Our main app
]

# Templates - where Django looks for HTML files
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],  # Project-level templates
    "APP_DIRS": True,           # Also check app-level templates/
    "OPTIONS": {
        "context_processors": [
            # Functions that add data to every template
            "django.template.context_processors.debug",
            "django.template.context_processors.request",
            "django.contrib.auth.context_processors.auth",
            "django.contrib.messages.context_processors.messages",
            "store.context_processors.categories",  # Our custom one
        ],
    },
}]

# Media files - user uploads
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Static files - CSS, JS, images
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

# Authentication & Login
LOGIN_REDIRECT_URL = "/"        # Redirect after successful login
LOGOUT_REDIRECT_URL = "/"       # Redirect after logout
LOGIN_URL = "/login/"           # Where to redirect for login
```

**Environment Variables (for production):**
```
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=example.com,www.example.com
```

**Warning:** Never set `DEBUG=True` in production!

---

#### 2. `onlinestore/urls.py`
**Purpose:** Root URL configuration - directs all incoming requests

```python
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),              # Admin panel
    path("", include("store.urls")),              # All store URLs
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# ↑ Serve uploaded media files during development
```

**Request Flow:**
```
Request to /product/5/
  ↓
Check urlpatterns:
  - /admin/ ? No
  - / ? Yes → include("store.urls")
  ↓
Check store/urls.py for /product/5/
```

---

#### 3. `onlinestore/wsgi.py`
**Purpose:** WSGI (Web Server Gateway Interface) entry point for production servers

```python
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "onlinestore.settings")
application = get_wsgi_application()
```

**Used by:** Gunicorn, uWSGI, Apache in production

**Don't modify** unless you know what you're doing!

---

#### 4. `onlinestore/asgi.py`
**Purpose:** ASGI (Asynchronous Server Gateway Interface) entry point for async servers

```python
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "onlinestore.settings")
application = get_asgi_application()
```

**Used by:** Daphne, Hypercorn for async/WebSocket support

**Currently:** Not used (WSGI/HTTP only), but available for future async features

---

### Application Core Files

#### 5. `store/models.py`
**Purpose:** Database schema definition and data access layer

**Models Defined:**
1. **Category** - Product categories
2. **Product** - Product catalog
3. **Order** - Customer orders
4. **OrderItem** - Line items in orders
5. **UserActivity** - User behavior tracking

**Key Features:**
- Foreign key relationships with proper `on_delete` handling
- Custom methods for calculations
- Proper string representations (`__str__`)
- Indexed fields for performance
- Metadata (`Meta` classes) for ordering and naming

**See Database Models section above for full details**

---

#### 6. `store/views.py`
**Purpose:** Business logic and request handling

**18 Functions/Views:**

```python
# Helper functions (internal)
_get_cart(request)          # Retrieve cart from session
_save_cart(request, cart)   # Save cart to session

# Public views
home(request)                       # Homepage with products
product_detail(request, id)         # Individual product page
add_to_cart(request, id)           # Add item to cart (POST)
remove_from_cart(request, id)      # Decrease quantity (POST)
delete_from_cart(request, id)      # Remove item completely (POST)
cart_view(request)                  # View shopping cart
checkout(request)                   # Process purchase (POST)
login_view(request)                 # User login
logout_view(request)                # User logout
register_view(request)              # User registration
order_success(request, order_id)    # Order confirmation page
```

**Authentication Decorators:**
- `@login_required`: Requires authenticated user
- `@require_http_methods(["POST"])`: Only accepts POST requests

**Transaction Management:**
- `@transaction.atomic`: All-or-nothing database operations in checkout

**See User Workflows section for detailed flow**

---

#### 7. `store/urls.py`
**Purpose:** App-level URL routing

```python
urlpatterns = [
    path("", views.home, name="home"),
    path("product/<int:id>/", views.product_detail, name="product_detail"),
    path("cart/", views.cart_view, name="cart"),
    path("add_to_cart/<int:id>/", views.add_to_cart, name="add_to_cart"),
    path("remove_from_cart/<int:id>/", views.remove_from_cart, name="remove_from_cart"),
    path("delete_from_cart/<int:id>/", views.delete_from_cart, name="delete_from_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("order/<int:order_id>/", views.order_success, name="order_success"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
]
```

**URL Parameters:**
- `<int:id>` - Integer product ID
- `<int:order_id>` - Integer order ID

**Template Usage:**
```html
<a href="{% url 'product_detail' product.id %}">
  View Product
</a>
```

---

#### 8. `store/forms.py`
**Purpose:** Form definitions for user input

```python
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False)
    
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
```

**Form Fields:**
- `username`: Required, must be unique
- `email`: Optional, must be valid email format
- `password1`: Required, must meet security requirements
- `password2`: Required, must match password1

**Built-in Validation:**
- Minimum password length (8 characters)
- Common password check
- Password similarity check
- Numeric password check

**Usage in View:**
```python
if request.method == "POST":
    form = RegisterForm(request.POST)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")
```

---

#### 9. `store/admin.py`
**Purpose:** Configure admin interface for each model

**ModelAdmin Classes:**

```python
# CategoryAdmin
- list_display: Shows ID, Name, Product Count
- search_fields: Search by name
- ordering: Sort alphabetically
- Custom method: product_count()

# ProductAdmin
- list_display: ID, Name, Category, Price
- list_filter: Filter by category
- search_fields: Search by name and tags

# OrderAdmin
- list_display: ID, User, Total, Created Date
- list_filter: Filter by date
- date_hierarchy: Navigate by Year/Month/Day
- search_fields: Search by username or order ID
- readonly_fields: created_at cannot be edited

# OrderItemAdmin
- list_display: ID, Order, Product, Quantity, Price
- list_filter: Filter by order date
- search_fields: Search by order ID or product name

# UserActivityAdmin
- list_display: ID, User, Product, Action, Timestamp
- list_filter: Filter by action type or date
- search_fields: Search by username or product name
```

---

#### 10. `store/context_processors.py`
**Purpose:** Make data available to all templates

```python
def categories(request):
    return {
        'categories': Category.objects.all().order_by('name'),
    }
```

**How It Works:**
1. Django calls this function for every page request
2. Adds `categories` to template context
3. All templates can access `{{ categories }}` variable
4. Prevents repetition in views

**Usage in Template:**
```html
{% for category in categories %}
  <a href="/?category={{ category.id }}">{{ category.name }}</a>
{% endfor %}
```

---

#### 11. `store/recommendations.py`
**Purpose:** Implement recommendation algorithms

**Three Functions:**

```python
get_user_favorite_category(user)
  - Input: User object
  - Returns: Category ID with most user activities
  - Used for personalized recommendations
  - Fallback: None if user has no activities

recommend_by_tags(product)
  - Input: Product object
  - Returns: List of similar products (same tags)
  - Max 8 products
  - Removes duplicates
  - Fallback: Products from same category

get_recommendations(user, limit=8)
  - Input: Authenticated user (or None)
  - Returns: List of recommended products
  - Logic:
    * If user logged in + has activities: user's favorite category
    * Else: Popular products (most views/purchases)
  - Limit: 8 products
```

**Recommendation Flow:**

```
User visits homepage
  ↓
Call get_recommendations(user)
  ↓
User authenticated?
  ├─ YES → get_user_favorite_category(user)
  │        ├─ Has favorite? YES → Return category products
  │        └─ No activities? → Skip to fallback
  └─ NO → Skip to fallback
  
FALLBACK: Popular products
  ├─ Annotate Count("activities") for each product
  └─ Order by popularity descending
  
Return up to 8 products
```

---

#### 12. `store/apps.py`
**Purpose:** App configuration

```python
class StoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "store"
```

**Explanation:**
- `default_auto_field`: All auto-increment IDs are 64-bit integers
- `name`: App name (same as folder name)

**Don't modify unless you know what you're doing!**

---

#### 13. `store/migrations/`
**Purpose:** Track database schema changes (version control for database)

**Migrations in Order:**
1. `0001_initial.py` - Created initial models (Category, Product, User Activity, Order)
2. `0002_alter_order_options_order_total.py` - Added total field to Order
3. `0003_alter_category_options_alter_category_name.py` - Made category name unique
4. `0004_remove_products_add_orderitem.py` - Removed old Products field, added OrderItem

**How Migrations Work:**
```
python manage.py makemigrations  → Detect model changes, create migration file
                                      ↓
python manage.py migrate          → Apply migrations to database
```

**Never manually edit migration files!**

---

#### 14. `manage.py`
**Purpose:** Django management command entry point

```python
#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "onlinestore.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError:
        raise ImportError(...)
    execute_from_command_line(sys.argv)

if __name__ == "__main__":
    main()
```

**Common Commands:**
```bash
python manage.py runserver        # Development server
python manage.py makemigrations   # Create migrations
python manage.py migrate          # Apply migrations
python manage.py createsuperuser  # Create admin user
python manage.py shell            # Python interactive shell
python manage.py seed_demo        # Populate demo data
```

---

### Template Files

#### 15. `store/templates/store/base.html`
**Purpose:** Base template with navigation bar - inherited by all pages

**Key Sections:**

```html
<nav class="navbar">
  <!-- Logo: "Online Store" -->
  <!-- Search bar: GET / with ?q=search_term -->
  <!-- Nav links: Cart, Login/Logout, Register -->
  <!-- User avatar with dropdown (if logged in) -->
</nav>

<div class="container">
  <!-- Flash messages (success, error, warning) -->
  {% for message in messages %}
    <div class="alert alert-{{ message.tags }}">
      {{ message }}
    </div>
  {% endfor %}
  
  <!-- Page content (filled by child template) -->
  {% block content %}{% endblock %}
</div>
```

**Navigation:**
- Logo links to homepage
- Search bar posts to `/?q={query}`
- Cart link to `/cart/`
- Login/Register for anonymous users
- User avatar dropdown for logged-in users (shows username)

**Bootstrap 5:** All pages use Bootstrap 5.3.2 for responsive design

---

#### 16. `store/templates/store/home.html`
**Purpose:** Homepage - display all products or filtered products

**Layout:**

```html
1. Category Filter Bar
   - "All" link (to show all products)
   - Links for each category
   - Current category highlighted in bold

2. "All Products" Section
   - Grid layout (4 columns on desktop)
   - Product cards with:
     * Product image
     * Product name (clickable)
     * Product price
   - Empty message if no products found

3. "Recommended" Section
   - "Recommended For You" (if logged in)
   - "Popular Products" (if anonymous)
   - Same grid layout as products
```

**Data Passed:**
```python
{
  'products': QuerySet of Product,
  'recommended': List of recommended Product,
  'selected_category': Category or None,
  'q': Search query string or '',
}
```

---

#### 17. `store/templates/store/product_detail.html`
**Purpose:** Individual product page with details and recommendations

**Layout:**

```html
1. Product Details
   - Image (left side, 50% width)
   - Name, Category, Description (right side, 50% width)
   - Price (large, prominently displayed)
   - "Add to Cart" button (green, prominent)

2. Recommended Section
   - "Recommended for You" heading
   - Similar products grid (same tags)
   - Fallback: Same category products
```

**Data Passed:**
```python
{
  'product': Product instance,
  'recommended': List of similar Product,
}
```

---

#### 18. `store/templates/store/cart.html`
**Purpose:** Shopping cart with quantity management and checkout

**Layout:**

```html
1. Cart Items Table
   - Column 1: Product name
   - Column 2: Quantity (with +/- buttons)
   - Column 3: Unit price
   - Column 4: Line total
   - Column 5: Remove button

2. Quantity Controls
   - "-" button: Decreases quantity
   - Qty display: Shows current quantity
   - "+" button: Increases quantity
   - Business rule: Can't go below 1 with - button, use Remove

3. Cart Summary
   - "Total: ₹X,XXX.XX"
   - "Proceed to Checkout" button (if logged in)
   - "Login to Checkout" link (if anonymous)

4. JavaScript AJAX
   - Click handlers on +/- and Remove buttons
   - Sends POST request with XMLHttpRequest header
   - Updates cart without page reload
   - Shows updated quantities and totals
```

**Data Passed:**
```python
{
  'cart_items': [
    {
      'product': Product,
      'quantity': int,
      'item_total': float,
    },
    ...
  ],
  'total': float,  # Cart total
}
```

---

#### 19. `store/templates/store/order_success.html`
**Purpose:** Order confirmation page after checkout

**Layout:**

```html
1. Heading
   - "Order Placed Successfully!"

2. Order Details Table
   - Header: Product | Quantity | Price | Total
   - Row per OrderItem with:
     * Product name
     * Quantity ordered
     * Price per unit
     * Line total
   - Footer: Grand Total

3. "Continue Shopping" Button
   - Links back to homepage
```

**Data Passed:**
```python
{
  'order': Order instance,
  'order_items': QuerySet of OrderItem,
  'total': float,  # Order total
}
```

---

#### 20. `store/templates/store/login.html`
**Purpose:** User login form

**Form Fields:**
- Username (text input)
- Password (password input)
- Submit button: "Login"
- Link: "No account? Register"

**Data Passed:**
```python
{
  'form': AuthenticationForm,  # Django built-in form
}
```

**Note:** Form rendered with `{{ form.as_p }}` (paragraph format)

---

#### 21. `store/templates/store/register.html`
**Purpose:** User registration form

**Form Fields:**
- Username (text input)
- Email (email input, optional)
- Password (password input, with requirements shown)
- Confirm Password (password input)
- Submit button: "Create Account"
- Link: "Already have an account? Login"

**Data Passed:**
```python
{
  'form': RegisterForm,  # Custom form from forms.py
}
```

---

#### 22. `store/management/commands/seed_demo.py`
**Purpose:** Populate database with demo data

**Command:**
```bash
python manage.py seed_demo
```

**Process:**
1. Get or create admin user (configurable via env vars)
2. Create 10 categories
3. For each of 33 products:
   - Create product in database
   - Generate placeholder image
   - Save image to /media/products/

**Image Generation:**
- Creates random 600×400 JPEG images
- Uses PIL/Pillow library
- Requires: `pip install Pillow`

**Environment Variables:**
```
ADMIN_USERNAME=shiva           # Admin username
ADMIN_PASSWORD=1234            # Admin password
ADMIN_FORCE=1                  # Force update if exists
```

---

## API Endpoints

### Public Endpoints

| Method | Endpoint | Purpose | Auth | Returns |
|--------|----------|---------|------|---------|
| GET | `/` | Homepage | None | HTML (all products) |
| GET | `/?category={id}` | Filter by category | None | HTML (category products) |
| GET | `/?q={query}` | Search products | None | HTML (matching products) |
| GET | `/product/{id}/` | Product details | None | HTML (product page) |
| POST | `/add_to_cart/{id}/` | Add to cart | None | Redirect/JSON |
| GET | `/cart/` | View cart | None | HTML (cart page) |
| POST | `/remove_from_cart/{id}/` | Decrease quantity | None | Redirect/JSON |
| POST | `/delete_from_cart/{id}/` | Remove item | None | Redirect/JSON |
| GET | `/login/` | Login form | None | HTML (login page) |
| POST | `/login/` | Authenticate | None | Redirect to home |
| GET | `/register/` | Registration form | None | HTML (register page) |
| POST | `/register/` | Create account | None | Redirect to home |
| GET | `/logout/` | Logout | Required | Redirect to home |

### Protected Endpoints

| Method | Endpoint | Purpose | Auth | Returns |
|--------|----------|---------|------|---------|
| POST | `/checkout/` | Create order | Required | Redirect to order page |
| GET | `/order/{id}/` | Order receipt | Required | HTML (order details) |

### Admin Endpoints

| URL | Purpose | Access |
|-----|---------|--------|
| `/admin/` | Admin dashboard | Superuser only |
| `/admin/auth/user/` | Manage users | Superuser only |
| `/admin/store/category/` | Manage categories | Superuser only |
| `/admin/store/product/` | Manage products | Superuser only |
| `/admin/store/order/` | View orders | Superuser only |
| `/admin/store/orderitem/` | View order items | Superuser only |
| `/admin/store/useractivity/` | View activities | Superuser only |

---

## Features & Functionality

### 1. User Authentication
- **Registration**: Create new account with username, email, password
- **Login**: Authenticate with username/password
- **Logout**: Destroy session
- **Password Security**:
  - Minimum 8 characters
  - Not similar to username
  - Not common passwords
  - Must not be entirely numeric

### 2. Product Catalog
- **Browse**: View all products in grid layout
- **Filter**: By category (single select)
- **Search**: By name or description (partial match, case-insensitive)
- **Details**: Full product information and similar products

### 3. Shopping Cart
- **Session-based**: Cart persists across browser sessions
- **Quantity Management**:
  - Increase: +1 button
  - Decrease: -1 button (minimum 1)
  - Remove: Delete entire item
- **Live Updates**: AJAX without page reload
- **Total Calculation**: Automatic sum of all items

### 4. Checkout & Orders
- **One-click Checkout**: "Proceed to Checkout" button
- **Order Validation**:
  - User must be logged in
  - Cart must not be empty
  - All products must exist
- **Atomic Transactions**: All-or-nothing order creation
- **Order History**: Customers can view past orders

### 5. Personalized Recommendations
- **For Logged-in Users**:
  - Learns favorite category from user activities
  - Recommends products from favorite category
  - Updates as user browses
- **For Anonymous Users**:
  - Shows most popular products
  - Based on view count and purchase count
- **On Product Page**:
  - Shows products with same tags
  - Fallback to same category

### 6. Admin Controls
- **Product Management**: Create, edit, delete, search
- **Category Management**: Create, edit, delete, view product count
- **Order Monitoring**: View all orders with customer info
- **Activity Tracking**: Monitor user behavior
- **Demo Data**: One-command database population

---

## Security & Configuration

### Security Features
✅ CSRF Protection: All forms have {% csrf_token %}  
✅ SQL Injection Prevention: Django ORM with parameterized queries  
✅ XSS Prevention: Template auto-escaping  
✅ Password Hashing: Django's PBKDF2 by default  
✅ Session Security: HTTP-only cookies  
✅ Authentication Decorators: @login_required on protected views  

### Configuration
**Development Settings:**
```
DEBUG = True
SECRET_KEY = "dev-key" (change in production!)
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]
```

**Production Settings:**
```
DEBUG = False
SECRET_KEY = (set via environment variable)
ALLOWED_HOSTS = (set via environment variable)
SECURE_HSTS_SECONDS = 31536000
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

---

## Installation & Setup

### Prerequisites
- Python 3.9+
- pip (Python package manager)
- Virtual environment

### Step-by-Step Setup

**1. Clone/Setup Project**
```bash
cd d:\DjangoProject\onlinestore
```

**2. Create Virtual Environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows PowerShell
```

**3. Install Dependencies**
```bash
pip install -r requirements.txt
```

**4. Apply Migrations**
```bash
python manage.py migrate
```

**5. Create Admin User** (Option A: Manual)
```bash
python manage.py createsuperuser
# Enter username, email, password
```

**OR Option B: Automated (with seed_demo)**
```bash
python manage.py seed_demo
# Creates admin user 'shiva' with password '1234'
# Also creates 10 categories and 33 sample products
```

**6. Run Development Server**
```bash
python manage.py runserver
```

**7. Access Application**
```
Homepage: http://localhost:8000/
Admin: http://localhost:8000/admin/
```

---

### Troubleshooting

**Database Issues:**
```bash
# Reset database (careful!)
rm db.sqlite3
python manage.py migrate

# Check database integrity
python manage.py check
```

**Migration Issues:**
```bash
# Show migration status
python manage.py showmigrations

# Fake migrations
python manage.py migrate --fake
```

**Static Files Issues:**
```bash
# Collect static files
python manage.py collectstatic --noinput
```

---

## Summary Table

| Aspect | Details |
|--------|---------|
| **Architecture** | Django MVT (Model-View-Template) |
| **Database** | SQLite3 (5 models, 4 migrations) |
| **Models** | Category, Product, Order, OrderItem, UserActivity |
| **Views** | 11 public/protected views + 2 helpers |
| **URLs** | 11 routes + admin panel |
| **Templates** | 8 HTML templates with Bootstrap 5 |
| **Users** | Authentication, registration, activity tracking |
| **Admin** | Full CRUD for all models + analytics |
| **Features** | Cart, search, recommendations, orders |
| **Security** | CSRF, XSS, SQL injection protection |
| **Performance** | Indexed fields, cached queries, AJAX updates |

---

**End of Complete Project Documentation**
