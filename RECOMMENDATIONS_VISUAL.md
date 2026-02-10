# Personalized Recommendations - Visual Summary

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│              PERSONALIZED RECOMMENDATIONS SYSTEM             │
└─────────────────────────────────────────────────────────────┘

Step 1: USER INTERACTION
┌─────────────────────────────────────────┐
│ User views product                      │
│ → UserActivity record created           │
│ (user, product, action, timestamp)      │
└─────────────────────────────────────────┘
                    ↓
Step 2: COLLECT HISTORY
┌─────────────────────────────────────────┐
│ Retrieve all user's activities          │
│ - Views                                 │
│ - Cart adds                             │
│ - Purchases                             │
└─────────────────────────────────────────┘
                    ↓
Step 3: ANALYZE PREFERENCES
┌─────────────────────────────────────────┐
│ Group activities by category            │
│ Count which category has most actions   │
│ Example:                                │
│  - Clothing: 5 activities               │
│  - Footwear: 2 activities               │
│  → Winner: Clothing                     │
└─────────────────────────────────────────┘
                    ↓
Step 4: GENERATE RECOMMENDATIONS
┌─────────────────────────────────────────┐
│ Show 8 products from favorite category  │
│ If no history → Show popular products   │
└─────────────────────────────────────────┘
                    ↓
Step 5: DISPLAY
┌─────────────────────────────────────────┐
│ Home page shows recommended products    │
│ User sees products matching preferences │
└─────────────────────────────────────────┘
```

---

## Function Breakdown

### Function 1: get_user_favorite_category(user)

```
INPUT: User object
OUTPUT: Category ID (most viewed/purchased by this user)

PROCESS:
  1. Get all UserActivity records for this user
  2. Group by product__category
  3. Count activities in each category
  4. Return category with highest count

EXAMPLE:
  User activities: [
    {product: Shirt, category: Clothing},
    {product: Jeans, category: Clothing},
    {product: Shoes, category: Footwear}
  ]
  
  Grouped:
    Clothing → 2 activities
    Footwear → 1 activity
  
  Result: Clothing (highest count)
```

---

### Function 2: recommend_by_tags(product, limit=8)

```
INPUT: Product object, limit=8
OUTPUT: List of 8 similar products

PROCESS:
  1. Extract tags from product (e.g., "blue, cotton, shirt")
  2. Search for products with matching tags
  3. Exclude the current product
  4. Return 8 products

USED ON: Product detail page
EXAMPLE:
  Viewing: "Blue T-Shirt" (tags: blue, cotton)
  
  Similar products found:
  - Blue Jeans (tag: blue)
  - Blue Jacket (tag: blue)
  - Cotton Shirt (tag: cotton)
  - etc...
  
  Show these on product detail page
```

---

### Function 3: get_recommendations(user, limit=8) - MAIN

```
INPUT: User object (or None), limit=8
OUTPUT: List of 8 recommended products

LOGIC:
  
  if user is logged in:
    favorite_category = get_user_favorite_category(user)
    
    if favorite_category exists:
      return 8 products from that category
    else:
      return 8 popular products
  else:
    return 8 popular products

FLOW DIAGRAM:
  
  ┌─ Is user logged in? ─┐
  │                      YES
  │                       ↓
  │              Find favorite category
  │                       ↓
  │         ┌─ Has favorite category? ─┐
  │         │                          YES
  │         │                           ↓
  │         │      Show category products ✓
  │         │
  │         NO
  │         │                           ↓
  │         └─ Show popular products ✓
  │
  NO (not logged in)
  │                      ↓
  │          Show popular products ✓
  └──────────────────────┘
```

---

## Database Query Explained

### Simplified Query:

```sql
SELECT 
    product.category_id,
    COUNT(*) as activity_count
FROM store_useractivity
WHERE user_id = 1
GROUP BY product.category_id
ORDER BY activity_count DESC
LIMIT 1;
```

**What it does:**
1. Find all activities for user_id = 1
2. Group by category
3. Count activities per category
4. Return category with most activities

---

## Real Example

### Scenario: Alice's Home Page

**Alice's Activity History:**
```
Nov 14, 10:00 - Viewed: Cotton T-Shirt (Category: Clothing)
Nov 14, 10:05 - Viewed: Blue Jeans (Category: Clothing)
Nov 14, 10:10 - Added to Cart: Black Shirt (Category: Clothing)
Nov 14, 10:15 - Viewed: Running Shoes (Category: Footwear)
Nov 14, 10:20 - Purchased: Running Shoes (Category: Footwear)
```

**Analysis:**
```
Clothing activities:  3 (1 view + 1 view + 1 cart)
Footwear activities: 2 (1 view + 1 purchase)

Favorite: Clothing (highest count)
```

**Result: Home page shows**
```
Recommended Products (from Clothing category):
1. Formal Shirt
2. Summer Dress
3. Denim Jacket
4. Casual T-Shirt
5. Cargo Pants
6. Woolen Sweater
7. Leather Jacket
8. Cotton Hoodie
```

Alice sees clothing products because that's what she interacts with most! ✓

---

## Fallback: No User History

### If Alice is brand new user:

```
Activity History: (empty)
Favorite Category: None

FALLBACK: Show Popular Products
  → Products viewed most by all users
  → Products purchased most by all users
  
Result: Alice sees trending products on home page
```

---

## Where It's Used

### 1. Home Page (`store/views.py - home()`)
```python
recommended = get_recommendations(request.user if request.user.is_authenticated else None)
# Displays under "Recommended For You" section
```

### 2. Product Detail Page (`store/views.py - product_detail()`)
```python
similar = recommend_by_tags(product)
# Displays under "Recommended for You" section
# Shows similar products with matching tags
```

---

## That's the Entire System! 🎯

**3 Simple Functions:**
1. ✓ `get_user_favorite_category()` - Find what user likes
2. ✓ `recommend_by_tags()` - Find similar products
3. ✓ `get_recommendations()` - Main function that decides what to show

**No Complex Math:**
- Just counting
- Just filtering
- Just grouping by category

**Perfect for Semester Project:**
- Uses curriculum concepts (ORM, models, queries)
- Implements real-world feature (recommendations)
- Easy to explain and understand
