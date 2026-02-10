from __future__ import annotations

import os
import random
from pathlib import Path

from django.conf import settings
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

try:
    from PIL import Image
except Exception:  # pragma: no cover - Pillow missing
    Image = None
from io import BytesIO

from store.models import Category, Product


class Command(BaseCommand):
    help = (
        "Seed demo categories, products with generated images, and admin user. "
        "Uses ADMIN_USERNAME, ADMIN_PASSWORD env vars; set ADMIN_FORCE=1 to overwrite password."
    )

    def handle(self, *args, **options):
        self.stdout.write("Seeding demo data...")

        # Admin user configuration from environment
        username = os.environ.get("ADMIN_USERNAME", "shiva")
        password = os.environ.get("ADMIN_PASSWORD", "1234")
        force_update = os.environ.get("ADMIN_FORCE", "0") in ("1", "true", "True")

        admin, created = User.objects.get_or_create(
            username=username,
            defaults={
                "is_staff": True,
                "is_superuser": True,
                "email": f"{username}@example.com",
            },
        )
        if created:
            admin.set_password(password)
            admin.save()
            self.stdout.write(self.style.SUCCESS(f"Created admin user '{username}' with provided password"))
        else:
            if not admin.is_staff or not admin.is_superuser:
                admin.is_staff = True
                admin.is_superuser = True
                admin.save()
            if force_update:
                admin.set_password(password)
                admin.save()
                self.stdout.write(self.style.WARNING(f"Updated admin '{username}' password (ADMIN_FORCE=1)"))
            else:
                self.stdout.write(self.style.WARNING(f"Admin '{username}' already exists; password not changed (set ADMIN_FORCE=1 to overwrite)"))

        # Categories
        category_names = [
            "Electronics",
            "Books",
            "Clothing",
            "Home & Kitchen",
            "Sports & Outdoors",
            "Beauty & Personal Care",
            "Toys & Games",
            "Accessories",
            "Furniture",
            "Garden & Outdoor",
        ]
        categories: list[Category] = []
        for name in category_names:
            cat, _ = Category.objects.get_or_create(name=name)
            categories.append(cat)

        # Ensure media directory exists
        (Path(settings.MEDIA_ROOT) / "products").mkdir(parents=True, exist_ok=True)

        # Helper to generate a simple image and return ContentFile
        def generate_image(width: int = 600, height: int = 400, color: tuple[int, int, int] | None = None) -> ContentFile:
            if Image is None:
                raise RuntimeError(
                    "Pillow is required to generate images. Install it with 'pip install Pillow'."
                )
            if color is None:
                color = (random.randint(50, 200), random.randint(50, 200), random.randint(50, 200))
            img = Image.new("RGB", (width, height), color=color)
            buffer = BytesIO()
            img.save(buffer, format="JPEG", quality=85)
            return ContentFile(buffer.getvalue())

        # Products - 33 products across 8 categories
        demo_products = [
            # Electronics (5 items)
            ("Bluetooth Speaker", "Portable wireless speaker with crystal clear sound.", 1299.0, "Electronics", "audio,speaker,bluetooth,portable"),
            ("Smart Watch", "Fitness tracker with heart rate monitor and notifications.", 2999.0, "Electronics", "watch,smart,fitness,wearable"),
            ("Power Bank", "20000mAh fast charging portable battery pack.", 899.0, "Electronics", "power,bank,charger,portable"),
            ("Wireless Headphones", "Noise-cancelling over-ear headphones with premium sound.", 2499.0, "Electronics", "audio,headphones,wireless,noise-cancelling"),
            ("USB Hub", "4-port USB 3.0 hub for multiple device connections.", 599.0, "Electronics", "usb,hub,computer,accessory"),
            
            # Books (4 items)
            ("Python Crash Course", "Learn Python programming from scratch with hands-on projects.", 799.0, "Books", "book,python,programming,education"),
            ("Django for Beginners", "Build web applications with Django framework.", 899.0, "Books", "book,django,web,development"),
            ("Atomic Habits", "Transform your life with small daily changes.", 599.0, "Books", "book,self-help,productivity,habits"),
            ("Think Like a Monk", "Wisdom for finding purpose and peace in daily life.", 699.0, "Books", "book,mindfulness,spirituality,self-help"),
            
            # Clothing (4 items)
            ("Denim Jacket", "Classic blue denim jacket for all seasons.", 1999.0, "Clothing", "clothes,jacket,denim,casual"),
            ("Formal Shirt", "Premium cotton formal shirt for office wear.", 1299.0, "Clothing", "clothes,shirt,formal,office"),
            ("Cotton T-Shirt", "Comfortable 100% cotton t-shirt in various colors.", 599.0, "Clothing", "clothes,tshirt,cotton,casual"),
            ("Summer Dress", "Light and breezy floral summer dress.", 1599.0, "Clothing", "clothes,dress,summer,floral"),
            
            # Home & Kitchen (4 items)
            ("Mixer Grinder", "3-jar mixer grinder for all your cooking needs.", 2499.0, "Home & Kitchen", "kitchen,appliance,mixer,grinder"),
            ("Electric Kettle", "Stainless steel electric kettle with auto shut-off.", 899.0, "Home & Kitchen", "kitchen,appliance,kettle,electric"),
            ("LED Lamp", "Modern LED desk lamp with adjustable brightness.", 699.0, "Home & Kitchen", "home,lamp,led,lighting"),
            ("Cushion Set", "Set of 4 decorative cushions for sofa or bed.", 999.0, "Home & Kitchen", "home,cushion,decor,sofa"),
            
            # Sports & Outdoors (4 items)
            ("Football", "Professional quality football for training and matches.", 899.0, "Sports & Outdoors", "sports,football,ball,outdoor"),
            ("Yoga Mat", "Non-slip premium yoga mat with carrying strap.", 1299.0, "Sports & Outdoors", "sports,yoga,mat,fitness"),
            ("Cricket Bat", "Willow cricket bat with premium grip handle.", 2499.0, "Sports & Outdoors", "sports,cricket,bat,outdoor"),
            ("Dumbbells Set", "Pair of 5kg adjustable dumbbells for home workout.", 1999.0, "Sports & Outdoors", "sports,dumbbells,fitness,gym"),
            
            # Beauty & Personal Care (4 items)
            ("Hair Dryer", "Professional hair dryer with multiple heat settings.", 1499.0, "Beauty & Personal Care", "beauty,hair,dryer,styling"),
            ("Face Cream", "Moisturizing face cream with SPF for daily use.", 699.0, "Beauty & Personal Care", "beauty,skincare,cream,moisturizer"),
            ("Perfume", "Long-lasting fragrance perfume for men and women.", 1299.0, "Beauty & Personal Care", "beauty,perfume,fragrance,cosmetic"),
            ("Lipstick Set", "Set of 6 matte lipsticks in trending shades.", 999.0, "Beauty & Personal Care", "beauty,lipstick,makeup,cosmetic"),
            
            # Toys & Games (4 items)
            ("Lego Set", "Creative building blocks set for kids and adults.", 1999.0, "Toys & Games", "toys,lego,building,creative"),
            ("RC Car", "Remote control car with rechargeable battery.", 1499.0, "Toys & Games", "toys,rc,car,remote-control"),
            ("Puzzle Box", "1000-piece jigsaw puzzle for brain training.", 599.0, "Toys & Games", "toys,puzzle,brain,game"),
            ("Barbie Doll", "Classic Barbie doll with accessories and outfit.", 899.0, "Toys & Games", "toys,doll,barbie,collectible"),
            
            # Accessories (4 items)
            ("Wrist Watch", "Elegant analog wrist watch with leather strap.", 1999.0, "Accessories", "accessories,watch,timepiece,leather"),
            ("Sunglasses", "UV protection sunglasses with polarized lenses.", 1299.0, "Accessories", "accessories,sunglasses,uv,protection"),
            ("Leather Wallet", "Genuine leather wallet with multiple card slots.", 899.0, "Accessories", "accessories,wallet,leather,cardholder"),
            ("Backpack", "Durable backpack with laptop compartment and water bottle holder.", 1599.0, "Accessories", "accessories,backpack,bag,laptop"),
            # Furniture (4 items)
            ("Wooden Dining Table", "Solid wood dining table for 4 people with a natural finish.", 12999.0, "Furniture", "furniture,dining,wood,table"),
            ("Office Chair", "Ergonomic office chair with lumbar support and adjustable height.", 5999.0, "Furniture", "furniture,chair,office,ergonomic"),
            ("Bookshelf", "6-shelf wooden bookshelf for home or office storage.", 3999.0, "Furniture", "furniture,bookcase,storage,wood"),
            ("3-Seater Sofa", "Comfortable 3-seater sofa with removable cushions.", 24999.0, "Furniture", "furniture,sofa,sofa-set,living-room"),

            # Garden & Outdoor (4 items)
            ("Patio Chair Set", "Set of 2 weather-resistant patio chairs with cushions.", 6999.0, "Garden & Outdoor", "garden,outdoor,chair,patio"),
            ("Lawn Mower", "Lightweight cordless lawn mower for small to medium lawns.", 11999.0, "Garden & Outdoor", "garden,lawn,mower,cordless"),
            ("Outdoor String Lights", "LED string lights for patio and garden decoration.", 1299.0, "Garden & Outdoor", "garden,lighting,outdoor,string-lights"),
            ("Garden Hose Reel", "Durable hose reel with 30m garden hose included.", 3999.0, "Garden & Outdoor", "garden,hose,reel,watering"),
        ]

        for name, desc, price, cat_name, tags in demo_products:
            category = next(c for c in categories if c.name == cat_name)
            product, created = Product.objects.get_or_create(
                name=name,
                defaults={
                    "description": desc,
                    "price": price,
                    "category": category,
                    "tags": tags,
                },
            )
            if created or not product.image:
                img_file = generate_image()
                filename = f"{name.lower().replace(' ', '_')}.jpg"
                product.image.save(filename, img_file, save=True)

        self.stdout.write(self.style.SUCCESS("Demo data seeding complete."))


