from django.contrib import admin

from .models import Category, Product, Order, OrderItem, UserActivity


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "product_count")
    search_fields = ("name",)
    ordering = ("name",)
    list_filter = ("name",)
    
    def product_count(self, obj):
        """Display number of products in this category"""
        return obj.products.count()
    product_count.short_description = "Products"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price")
    list_filter = ("category",)
    search_fields = ("name", "tags")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "total", "created_at")
    list_filter = ("created_at",)
    date_hierarchy = "created_at"
    search_fields = ("user__username", "id")
    readonly_fields = ("created_at",)


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "product", "quantity", "price")
    list_filter = ("order__created_at",)
    search_fields = ("order__id", "product__name")


@admin.register(UserActivity)
class UserActivityAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "product", "action", "timestamp")
    list_filter = ("action", "timestamp")
    search_fields = ("user__username", "product__name")


