from django.contrib.auth.models import User
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, db_index=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    tags = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to="products/")

    def tag_list(self) -> list[str]:
        if not self.tags:
            return []
        return [t.strip().lower() for t in self.tags.split(",") if t.strip()]

    def __str__(self) -> str:
        return self.name


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    total = models.FloatField(default=0.0, help_text="Total order amount")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Order #{self.pk} by {self.user.username} - ₹{self.total:.2f}"
    
    def calculate_total(self) -> float:
        """Calculate total from order items"""
        if self.total > 0:
            return self.total
        return sum(item.get_total() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.FloatField()  # Store price at time of order

    def get_total(self) -> float:
        return self.price * self.quantity

    def __str__(self) -> str:
        return f"{self.product.name} x{self.quantity} (Order #{self.order.id})"


class UserActivity(models.Model):
    ACTION_VIEW = "view"
    ACTION_CART = "cart"
    ACTION_PURCHASE = "purchase"

    ACTION_CHOICES = [
        (ACTION_VIEW, "View"),
        (ACTION_CART, "Cart"),
        (ACTION_PURCHASE, "Purchase"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="activities")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="activities")
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-timestamp"]

    def __str__(self) -> str:
        return f"{self.user.username} {self.action} {self.product.name}"


