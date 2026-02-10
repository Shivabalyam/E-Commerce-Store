# How Personalized Recommendations Work in Your Project

## Simple Overview

The recommendation system shows different products to each user based on **what they have viewed or purchased**.

---

## What Data is Tracked?

Your app tracks **User Activity** in 3 ways:

1. **VIEW** - When user clicks on a product
2. **CART** - When user adds product to cart
3. **PURCHASE** - When user completes an order

This activity is saved in the `UserActivity` table with:
- `user` - Which user did the action
- `product` - Which product
- `action` - What action (view/cart/purchase)
- `timestamp` - When it happened

---

## How Recommendations Are Generated

### **Step 1: Find User's Favorite Category**

```
User's Activity History:
  - Viewed: T-Shirt (Category: Clothing)
  - Viewed: Jeans (Category: Clothing)
  - Viewed: Shirt (Category: Clothing)
  - Viewed: Shoes (Category: Footwear)
  - Purchased: Shoes (Category: Footwear)

Count by Category:
  - Clothing: 3 activities
  - Footwear: 2 activities

Winner: Clothing (most activities)
```

### **Step 2: Show Products from Favorite Category**

```
Favorite Category = Clothing

Show 8 products from Clothing category:
  - Blue T-Shirt
  - Red T-Shirt
  - Black Jeans
  - etc...
```

### **Step 3: If User Has No History**

If a new user has no activities yet:
```
Show Popular/Trending Products instead:
  - Products viewed most by all users
  - Products purchased most by all users
```

---

## Functions Explained

### **1. `get_user_favorite_category(user)`**

**What it does:** Finds which category the user interacts with most.

**How it works:**
```python
# Get all user's activities
UserActivity.objects.filter(user=user)

# Group by category and count
.values("product__category").annotate(count=Count("id"))

# Sort by count (highest first)
.order_by("-count")

# Take the top one
return activities[0]["product__category"]
```

**Example:**
- User viewed 5 clothing products
- User viewed 2 shoe products
- Returns: Clothing category ID

---

### **2. `recommend_by_tags(product, limit=8)`**

**What it does:** Shows similar products on product detail page.

**How it works:**
```
User viewing "Blue T-Shirt" (tags: blue, t-shirt, cotton)

Find products with "blue" tag:
  - Blue Jeans
  - Blue Jacket
  - Blue Shirt
  
Show these 8 products
```

---

### **3. `get_recommendations(user, limit=8)` - MAIN FUNCTION**

**What it does:** Decides what products to show on home page.

**Flow:**

```
if user is logged in:
    find their favorite category
    
    if they have a favorite category:
        show 8 products from that category
    
    else (no favorite category yet):
        show popular products

else (user not logged in):
    show popular products (for everyone)
```

---

## Where It's Used in Your Project

### **1. Home Page** (`home` view)
```python
recommended = get_recommendations(request.user)
# Shows 8 products based on user's history
```

### **2. Product Detail Page** (`product_detail` view)
```python
similar = recommend_by_tags(product)
# Shows 8 similar products based on tags
```

---

## Example Scenario

### **User Journey:**

**Day 1: New User**
- Visits home page
- Sees popular products (no history yet)
- Views: T-Shirt (Clothing category) - Activity saved
- Views: Jeans (Clothing category) - Activity saved

**Day 2: User Returns**
- Visits home page
- System finds: User viewed Clothing 2 times
- **Shows: 8 products from Clothing category**

**Day 3: User Buys from Different Category**
- Views: Running Shoes (Footwear category) - Activity saved
- Views: Sneakers (Footwear category) - Activity saved
- Now activities: Clothing (2), Footwear (2)
- **Shows: Mix based on most recent activities**

---

## Key Points

1. **No Complex Math** - Just counting and filtering
2. **Simple Logic** - Find favorite category → Show products from it
3. **Fallback** - If no history → Show popular products
4. **User Privacy** - Only tracks within your app

---

## Database Tables Involved

```
UserActivity Table:
┌─────────┬──────────┬─────────┬───────────┐
│ user_id │ product  │ action  │ timestamp │
├─────────┼──────────┼─────────┼───────────┤
│    1    │ T-Shirt  │  view   │ Nov 14    │
│    1    │ Jeans    │  view   │ Nov 14    │
│    1    │ T-Shirt  │  cart   │ Nov 14    │
│    1    │ T-Shirt  │purchase │ Nov 14    │
└─────────┴──────────┴─────────┴───────────┘

Query: Count views/carts/purchases by category
Result: Show category with most activities
```

---

## That's It!

Your recommendation system is **simple and effective**:
- ✓ Tracks what users do
- ✓ Finds their preferences
- ✓ Shows relevant products
- ✓ Falls back to popular if needed

No machine learning, no complex algorithms - just **simple counting and filtering**! 🎯
