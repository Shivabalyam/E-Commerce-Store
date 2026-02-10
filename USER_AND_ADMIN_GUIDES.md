# Online Store - User & Admin Guides

---

## Table of Contents
1. [End-User Guide](#end-user-guide)
2. [Admin User Guide](#admin-user-guide)
3. [Quick Reference](#quick-reference)
4. [FAQ & Troubleshooting](#faq--troubleshooting)

---

## End-User Guide

### For Regular Customers

#### Getting Started

**Step 1: Visit the Homepage**
```
Open browser → http://localhost:8000/
```

You'll see:
- Top navigation bar with search, cart, and login buttons
- Category filters on the left
- Product grid in the center
- Recommended products section at bottom

**Step 2: Create Account** (Optional - can browse as guest)
```
Click "Register" button → top right
Fill form:
  Username: your_username
  Email: your@email.com (optional)
  Password: Choose strong password (min 8 chars)
  Confirm Password: Repeat password
Click "Create Account"
```

Auto-logged in after registration.

**Step 3: Login** (If already have account)
```
Click "Login" button → top right
Enter:
  Username: your_username
  Password: your_password
Click "Login"
```

Your username appears in top right.

---

### Browsing Products

#### View All Products
```
On homepage:
- All products displayed in grid (4 per row on desktop)
- Scroll down to see more
- Each product shows: Image, Name, Price (₹)
```

#### Filter by Category
```
Method 1: Click category in filter bar
  - "All" → Shows all products
  - "Electronics" → Only electronics
  - "Books" → Only books
  - etc.

Method 2: Use homepage category links
  - Category highlighted when selected
  - Click "All" to reset

Note: Only one category at a time
```

#### Search for Products
```
1. Click search bar at top (magnifying glass icon)
2. Type search term: "python" or "book" or "phone"
3. Press Enter or click Search button
4. Results shown: all products with matching name/description

Examples:
  "python" → Python Crash Course, Django for Beginners
  "phone" → iPhone, Galaxy, Pixel, OnePlus, etc.
  "shirt" → All shirt products
```

---

### Viewing Product Details

#### View Single Product
```
1. Click any product card
2. Redirected to product detail page
3. Page shows:
   - Large product image (left side)
   - Product name, category, description (right side)
   - Price (₹X,XXX.XX)
   - "Add to Cart" button
   
4. Below: "Recommended for You" section
   - Similar products (by tags)
   - Click to view those products
```

#### Product Information
```
- Name: Product title
- Category: Which category product belongs to
- Description: Detailed product information
- Price: How much it costs (in Indian Rupees)
- Tags: Product keywords (not visible but used for recommendations)
```

---

### Shopping Cart

#### Add Products to Cart
```
Option 1: From homepage
  1. Click on product → Detail page
  2. Click "Add to Cart" button
  3. Redirected to cart page
  4. Success message shown

Option 2: Quick add (if JavaScript enabled)
  1. From homepage, click product card again
  2. "Add to Cart" buttons are AJAX-enabled
  3. Cart updates without page reload
  4. Toast notification shows new quantities
```

#### View Cart
```
1. Click "Cart" link in navbar (top right)
2. See all items in cart:
   ┌────────────┬──────────┬──────┬────────┐
   │ Product    │ Quantity │ Price│ Total  │
   ├────────────┼──────────┼──────┼────────┤
   │ iPhone     │ [- 1 +]  │ 99999│ 99,999 │
   │ Case       │ [- 1 +]  │ 1999 │ 1,999  │
   └────────────┴──────────┴──────┴────────┘
   
   TOTAL: ₹101,998
```

#### Manage Quantities
```
Three options per item:

1. INCREASE QUANTITY
   Click "+" button next to quantity
   Qty: 1 → 2
   Item total updated
   
2. DECREASE QUANTITY
   Click "-" button next to quantity
   Qty: 2 → 1
   Item total updated
   Note: Can't go below 1 with minus (use Remove)
   
3. REMOVE ITEM
   Click "Remove" button
   Item deleted from cart
   Cart total recalculated
```

#### Cart Updates
```
- Cart total automatically calculated
- Updates live (no page reload needed)
- If product deleted (by admin), removed from cart
- Cart persists even if you leave website
  (Stored in session for 2 weeks)
```

#### Empty Cart
```
If cart is empty:
- "Your cart is empty" message shown
- "Continue Shopping" link available
- Checkout button not available
```

---

### Checkout & Orders

#### Checkout
```
Requirements to checkout:
✓ Must be logged in
✓ Cart must not be empty
✓ All products must still exist

Process:
1. Login if not already logged in
2. Add products to cart
3. Go to /cart/
4. Click "Proceed to Checkout" button
5. Confirm order
6. Redirected to order receipt

NOT logged in?
- "Login to Checkout" link shown instead
- Click to login, then return to cart
```

#### Order Confirmation
```
After successful checkout:
1. Redirected to /order/{order_id}/ page
2. Shows order summary:
   
   Order Placed Successfully!
   
   Order Details
   ┌────────────────┬───────┬──────┬────────┐
   │ Product        │ Qty   │ Price│ Total  │
   ├────────────────┼───────┼──────┼────────┤
   │ iPhone         │ 1     │ 99999│ 99,999 │
   │ Case           │ 1     │ 1999 │ 1,999  │
   └────────────────┴───────┴──────┴────────┘
   
   Grand Total: ₹101,998
   
3. "Continue Shopping" button → Back to homepage
4. Cart automatically cleared
```

#### Order Records
```
Orders are permanent:
- Cannot modify order after placing
- Cannot cancel from customer panel
- Admin can modify if needed
- Order prices locked at purchase time
  (Even if admin changes price later)
```

---

### Recommendations

#### Personalized Recommendations (Logged In)
```
Based on your browsing/purchase history:

1. System tracks every product you:
   - View (detail page)
   - Add to cart
   - Purchase

2. Finds your "favorite category"
   - Most activities in which category?
   - Example: Viewed 5 Electronics, 2 Books
   - Favorite: Electronics

3. Shows products from favorite category
   - Appears in "Recommended For You" section
   - On homepage
   - Updates as you browse more
```

#### Popular Products (Anonymous)
```
If you're NOT logged in:
- "Popular Products" shown instead
- Based on what other customers viewed/bought
- Most popular = most interactions
- Refreshed based on site activity
```

#### Similar Products (Product Page)
```
On any product detail page:
- "Recommended for You" section shows similar products
- Based on product tags
- Example: Viewing iPhone
  - Shows other phones (similar tags: smartphone)
  
How tags work:
- iPhone tags: "smartphone,apple,5g,camera"
- Finds other products with same tags
- Shows up to 8 similar items
```

---

### User Account

#### View Account Info
```
Click username avatar (top right) → Dropdown menu
- Shows "Hi, {username}"
- Click "Logout" to sign out
```

#### Logout
```
1. Click avatar (top right)
2. Select "Logout"
3. Logged out immediately
4. Session destroyed
5. Navbar shows "Login" and "Register"
```

#### Password Management
```
Password reset NOT implemented yet.
To change password:
- Admin can reset via Django admin
- Or use Django management commands

If forgotten:
- Contact site admin for password reset
```

---

## Admin User Guide

### Accessing Admin Panel

#### Login to Admin
```
1. Visit http://localhost:8000/admin/
2. See Django admin login form
3. Enter credentials:
   Username: shiva (default)
   Password: 1234 (default)
4. Click "Log in"
5. See admin dashboard
```

#### Admin Dashboard
```
Main admin interface shows:

AUTHENTICATION AND AUTHORIZATION
├─ Users
│  └─ Manage user accounts
└─ Groups
   └─ Manage user groups (not used)

STORE
├─ Categories
│  └─ Manage product categories
├─ Products
│  └─ Manage products
├─ Orders
│  └─ View customer orders
├─ Order items
│  └─ View individual order lines
└─ User activities
   └─ Track user behavior
```

---

### Managing Categories

#### View All Categories
```
Click "Categories" in admin
Shows table:
┌─────┬──────────────────┬──────────┐
│ ID  │ Name             │ Products │
├─────┼──────────────────┼──────────┤
│ 1   │ Electronics      │ 5        │
│ 2   │ Books            │ 4        │
│ 3   │ Clothing         │ 4        │
│ 4   │ Home & Kitchen   │ 4        │
│ ... │                  │ ...      │
└─────┴──────────────────┴──────────┘

Features:
- Search by name (top right)
- Sort by clicking column headers
- Click category name to edit
- Select checkbox for bulk actions
```

#### Add New Category
```
1. Click "Categories" → "Add Category" button
2. Form shows:
   Name: [___________________]
3. Enter category name
4. Click "Save"
5. Confirmation: "The category 'X' was added successfully"

Notes:
- Category names must be unique
- No duplicate names allowed
```

#### Edit Category
```
1. Click category name in list
2. Edit form displays
3. Change category name if needed
4. Click "Save"
5. Confirmation message shown

Note: Can't change category IDs
      (Used in products/orders)
```

#### Delete Category
```
1. Click category name
2. Click "Delete" button (bottom)
3. Confirmation page shows:
   "Are you sure?"
   Lists products in this category
4. Click "Yes, I'm sure" to confirm
5. Category deleted

WARNING:
- Deletes products in this category too
- Orders referencing this category preserved
```

---

### Managing Products

#### View All Products
```
Click "Products" in admin
Shows table:
┌────┬──────────────┬─────────────┬────────┐
│ ID │ Name         │ Category    │ Price  │
├────┼──────────────┼─────────────┼────────┤
│ 1  │ iPhone 15    │ Electronics │ 99,999 │
│ 18 │ Python Book  │ Books       │ 799    │
│ ... │              │             │        │
└────┴──────────────┴─────────────┴────────┘

Features:
- Search by name/tags (top right)
- Filter by category (left sidebar)
- Sort by clicking headers
- Click product name to edit
```

#### Add New Product
```
1. Click "Products" → "Add Product" button
2. Form fields:
   
   Name:        [___________________]
   Description: [___________________]
                [___________________]
   Price:       [___________________]
   Category:    [Dropdown: Select]
   Tags:        [___________________]
                (comma-separated)
   Image:       [Choose File]

3. Fill all required fields
4. For Image: Click "Choose File" and upload
5. Click "Save"

Example:
   Name: OnePlus 12
   Description: Latest flagship smartphone
   Price: 79999
   Category: Electronics
   Tags: smartphone,android,5g,camera
   Image: (upload oneplus_12.png)
```

#### Edit Product
```
1. Click product name in list
2. Edit form displays with current values
3. Modify any fields:
   - Name
   - Description
   - Price
   - Category
   - Tags
   - Image (upload new or keep current)
4. Click "Save"

Important:
- Price changes only affect NEW orders
- Old orders keep original prices
- Changing category updates filter
```

#### Upload/Change Product Image
```
1. In Add/Edit form, find "Image" field
2. Current image shown (if exists)
3. Click "Choose File" button
4. Select image from computer
5. Accepted formats: JPEG, PNG
6. Max size: ~5MB
7. Images stored in /media/products/
```

#### Delete Product
```
1. Click product name
2. Click "Delete" button
3. Confirmation shows:
   "Are you sure? This will also delete
    related objects (OrderItems, Activities)"
4. Click "Yes, I'm sure"
5. Product deleted

Effects of deletion:
- All OrderItems referencing this product: DELETED
- All UserActivities for this product: DELETED
- Orders themselves: KEPT (but items removed)
- Cart in active sessions: Item removed
```

#### Bulk Product Operations
```
If selecting multiple products (checkboxes):
1. Select checkbox next to product names
2. Select action: "Delete selected products"
3. Click "Go"
4. Confirmation page
5. Confirm deletion

Bulk operations available:
- Delete selected products
```

---

### Monitoring Orders

#### View All Orders
```
Click "Orders" in admin
Shows table:
┌────┬──────────┬────────────┬─────────────────────┐
│ ID │ Username │ Total      │ Created Date        │
├────┼──────────┼────────────┼─────────────────────┤
│ 1  │ alice    │ ₹101,998   │ 2025-11-15 19:21:55 │
│ 2  │ bob      │ ₹5,999     │ 2025-11-16 10:00:00 │
│ ... │          │            │                     │
└────┴──────────┴────────────┴─────────────────────┘

Features:
- Search by order ID or username (top right)
- Filter by date range (left sidebar):
  * Year
  * Month
  * Day
- Sort by clicking headers
- Click order ID to view details
```

#### View Order Details
```
1. Click order ID in list
2. Detailed view shows:

   Order 42
   Customer: alice
   Order Total: ₹101,998
   Created: 2025-11-15 19:21:55
   
   Items in Order:
   ┌─────────────────┬─────┬────────┐
   │ Product         │ Qty │ Price  │
   ├─────────────────┼─────┼────────┤
   │ iPhone 15 Pro   │ 1   │ 99,999 │
   │ Phone Case      │ 1   │ 999    │
   │ Screen Protector│ 1   │ 1,000  │
   └─────────────────┴─────┴────────┘

3. Can view linked objects:
   - Click username to view customer
   - Click product names to view products
```

#### Order Analytics
```
Using date filters to analyze:

1. Most recent orders:
   Filter: Last 7 days
   → View current sales

2. Monthly revenue:
   Filter: Specific month
   → Sum all order totals

3. Peak sales dates:
   Browse all orders
   → Notice patterns

Note: No built-in analytics dashboard
      (Can use Django filters to analyze)
```

---

### Monitoring Order Items

#### View All Order Items
```
Click "Order items" in admin
Shows table:
┌────┬────────┬──────────────┬─────┬────────┐
│ ID │ Order  │ Product      │ Qty │ Price  │
├────┼────────┼──────────────┼─────┼────────┤
│ 1  │ Order#1│ iPhone 15    │ 1   │ 99,999 │
│ 2  │ Order#1│ Phone Case   │ 1   │ 999    │
│ 3  │ Order#2│ Python Book  │ 2   │ 799    │
│ ...│        │              │     │        │
└────┴────────┴──────────────┴─────┴────────┘

Features:
- Search by order ID or product name
- Filter by order date (left sidebar)
- View each line item details
- Read-only (cannot modify)
```

#### Understand Order Item Data
```
Order Item shows what customer bought:

Field: Order
├─ Links to Order ID
└─ Click to view full order

Field: Product
├─ Links to product
└─ What customer purchased

Field: Quantity
└─ How many units ordered

Field: Price
└─ Unit price AT TIME OF PURCHASE
   (Not current price, frozen price!)
```

#### Calculate Item Total
```
From OrderItem, calculate:

Line Total = Quantity × Price

Example:
  Product: iPhone 15 Pro
  Quantity: 1
  Price: ₹99,999
  Line Total: 1 × 99,999 = ₹99,999
  
Note: All items' line totals = Order total
      ✓ Verify data consistency
```

---

### Tracking User Activity

#### View All User Activities
```
Click "User activities" in admin
Shows table:
┌────┬──────────┬──────────────┬──────────┬─────────────────┐
│ ID │ Username │ Product      │ Action   │ Timestamp       │
├────┼──────────┼──────────────┼──────────┼─────────────────┤
│ 1  │ alice    │ iPhone 15    │ view     │ 2025-11-15 19:20│
│ 2  │ alice    │ iPhone 15    │ cart     │ 2025-11-15 19:21│
│ 3  │ alice    │ iPhone 15    │ purchase │ 2025-11-15 19:21│
│ 4  │ bob      │ Python Book  │ view     │ 2025-11-15 19:22│
│ ...│          │              │          │                 │
└────┴──────────┴──────────────┴──────────┴─────────────────┘

Features:
- Search by username or product name
- Filter by action type (left sidebar):
  * view: Product viewed
  * cart: Added to cart
  * purchase: Purchased
- Filter by date range
- Sort by timestamp (newest first)
```

#### Analyze User Behavior
```
Questions you can answer:

1. Most viewed products:
   Count all "view" actions
   → Products with most views = popular

2. Conversion rate:
   Count "view" vs "purchase" for product X
   → X purchases / Y views = conversion %

3. Top customers:
   Count all activities by user
   → Customers with most interactions

4. Abandoned carts:
   "cart" action without "purchase" later
   → Products added but not bought

5. User journey:
   Click username → See all their activities
   → Track: view → cart → purchase flow
```

---

### Seeding Demo Data

#### Generate Sample Data
```
Command:
python manage.py seed_demo

What gets created:
1. Admin user: username=shiva, password=1234
2. 10 categories (Electronics, Books, etc.)
3. 33 products with descriptions and images
4. Sample images auto-generated

Output:
Seeding demo data...
Created admin user 'shiva' with provided password
Demo data seeding complete.
```

#### Customize Admin Credentials
```
Before running seed_demo:

Option 1: Update admin user later
python manage.py seed_demo
# Uses defaults: shiva / 1234
# Then go to /admin/ and change password

Option 2: Use environment variables
Windows PowerShell:
$env:ADMIN_USERNAME = "myusername"
$env:ADMIN_PASSWORD = "mypassword"
python manage.py seed_demo

Option 3: Force update existing admin
$env:ADMIN_FORCE = "1"
python manage.py seed_demo
# Resets password for existing admin
```

#### Remove Demo Data
```
If you want to start fresh:

1. Delete database:
   rm db.sqlite3

2. Apply migrations (recreate tables):
   python manage.py migrate

3. Seed again if needed:
   python manage.py seed_demo

WARNING: This deletes ALL data!
- All users
- All orders
- All products
- All customer data

Backup first if important!
```

---

## Quick Reference

### Admin Username/Password
```
Default:
  Username: shiva
  Password: 1234

Change in admin:
  /admin/auth/user/
  Click "shiva" user
  Click "Change password" link
```

### Common Admin URLs
```
/admin/                      → Dashboard
/admin/store/category/       → Manage categories
/admin/store/product/        → Manage products
/admin/store/order/          → View orders
/admin/store/orderitem/      → View order items
/admin/store/useractivity/   → View user activities
/admin/auth/user/            → Manage users
```

### Customer URLs
```
/                  → Homepage (products)
/product/{id}/     → Product details
/cart/             → Shopping cart
/checkout/         → Checkout (POST only)
/order/{id}/       → Order receipt
/login/            → Login page
/register/         → Registration page
/logout/           → Logout
```

### Database Files
```
db.sqlite3         → Main database (all data)
                      Delete this to reset

Media files:
media/products/    → Product images
                      Uploaded via admin

Static files:
static/            → CSS, JS, images
                      Django static files
```

---

## FAQ & Troubleshooting

### For Customers

**Q: How do I create an account?**
```
A: Click "Register" button → Fill form with username, 
   email (optional), password → Click "Create Account"
   Auto-logged in after registration
```

**Q: Can I browse products without an account?**
```
A: Yes! View products, search, filter without login.
   But must login to purchase/checkout.
```

**Q: How do I reset my password?**
```
A: Password reset NOT currently implemented.
   Contact site admin to reset password.
```

**Q: Why can't I remove items with the minus button?**
```
A: Design choice: minus decreases by 1 (min qty is 1).
   To fully remove, click "Remove" button.
```

**Q: Do I need to login to checkout?**
```
A: Yes! Must be logged in to place orders.
   Checkout button only available when authenticated.
```

**Q: Can I modify my order after placing it?**
```
A: No. Orders are final once placed.
   Contact admin if you need to make changes.
```

**Q: Why are prices different on my receipt?**
```
A: Prices are locked at time of purchase.
   If admin changes prices later, your order 
   still shows original prices you paid.
   This ensures fairness and prevents price disputes.
```

---

### For Admins

**Q: How do I add a new product?**
```
A: Go to /admin/ → Products → "Add Product" button
   Fill: Name, Description, Price, Category, Tags, Image
   Click Save
```

**Q: Can I change product prices?**
```
A: Yes, but only affects NEW orders.
   Old orders keep their locked prices.
   See order_success.html for past prices.
```

**Q: How do I delete a product?**
```
A: Go to /admin/ → Products → Click product name
   Click "Delete" button → Confirm
   
   Warning: Deletes associated OrderItems and Activities
   But Orders themselves are preserved
```

**Q: What happens if I delete a category?**
```
A: All products in that category are deleted too!
   OrderItems get deleted
   But Orders themselves are preserved
```

**Q: Can I see which products are most popular?**
```
A: Go to User Activities
   Filter by action="view"
   Count activities per product
   Products with most activities = most popular
   
   Or use SQL:
   SELECT product_id, COUNT(*) FROM store_useractivity
   GROUP BY product_id
   ORDER BY COUNT(*) DESC
```

**Q: How do I understand a customer's purchase history?**
```
A: Go to Orders
   Search by username
   View all orders from that customer
   
   Or go to User Activities
   Filter by username
   See all their views, cart adds, purchases
```

**Q: How do I generate sales reports?**
```
A: Current admin doesn't have built-in reports.
   Workarounds:
   
   1. Use Django admin filters:
      Orders → Filter by date range
      
   2. Use Django shell:
      python manage.py shell
      >>> from store.models import Order
      >>> Order.objects.filter(
      ...   created_at__gte='2025-11-01'
      ... ).aggregate(Sum('total'))
      
   3. Export via admin:
      Orders → Select all → Export (if configured)
```

**Q: What if I accidentally delete something?**
```
A: Option 1: Restore from backup
   (If you have database backups)
   
   Option 2: Start fresh
   rm db.sqlite3
   python manage.py migrate
   python manage.py seed_demo
   
   Option 3: Manual recovery
   Manually re-enter data
   (Tedious!)
   
   Lesson: Always backup before bulk deletions!
```

**Q: How do I change admin password?**
```
A: Go to /admin/auth/user/
   Click "shiva" user
   Click "Change password" link
   Enter new password
   Click "Change password"
```

**Q: How many products should I have?**
```
A: No limit enforced.
   Performance considerations:
   - ~100 products: No issues
   - ~1000 products: Still fine with indexing
   - ~10000+ products: May need optimization
   
   Currently SQLite (fine for learning/testing)
   For production with many products:
   Consider PostgreSQL or MySQL
```

---

### Technical Troubleshooting

**Q: Getting "TemplateDoesNotExist" error**
```
A: Templates not found. Check:
   1. Templates in correct folder:
      store/templates/store/
   2. Template name matches in view:
      render(request, "store/home.html", ...)
   3. Run: python manage.py check
```

**Q: Getting "No module named 'store'" error**
```
A: App not installed. Check settings.py:
   INSTALLED_APPS = [
       ...
       "store",  # Must be here
   ]
   Then: python manage.py migrate
```

**Q: Database locked error**
```
A: DB being used by another process
   Solution: 
   1. Close all terminals running Django
   2. Delete db.sqlite3 if not needed
   3. Run: python manage.py migrate
```

**Q: Images not showing**
```
A: Check:
   1. Images actually uploaded to /media/products/
   2. MEDIA_URL and MEDIA_ROOT in settings.py correct
   3. In development, urls.py includes:
      + static(settings.MEDIA_URL, ...)
   4. Image paths are correct in templates:
      {{ product.image.url }}
```

---

**End of User & Admin Guides**
