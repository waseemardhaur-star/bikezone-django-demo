"""
TOPIC: custom management command. Run with:

    python manage.py seed_data

Gives the class (your own BaseCommand subclass) a chance to run plain
Python against the ORM -- perfect for demo/seed data instead of typing
it all by hand in the admin before class.
"""
from django.core.management.base import BaseCommand

from shop.models import Bike, Category

CATEGORIES = ["Mountain", "Road", "Electric", "Kids"]

# TOPIC: a list of dicts -- a very common way plain Python data is shaped
# before it becomes model instances.
BIKES = [
    {"name": "Trailblazer X1", "category": "Mountain", "price": 54999, "stock": 8,
     "is_featured": True,
     "image_url": "https://images.unsplash.com/photo-1544191696-102152b9f6d0",
     "description": "Full-suspension mountain bike built for rough trails."},
    {"name": "Trailblazer X1 Pro", "category": "Mountain", "price": 72999, "stock": 3,
     "image_url": "https://images.unsplash.com/photo-1576435728678-68d0fbf94e91",
     "description": "Carbon-frame upgrade of the X1 with hydraulic disc brakes."},
    {"name": "Velocity Road Pro", "category": "Road", "price": 68999, "stock": 5,
     "is_featured": True,
     "image_url": "https://images.unsplash.com/photo-1485965120184-e220f721d03e",
     "description": "Lightweight aluminium frame built for speed on tarmac."},
    {"name": "Velocity Road Lite", "category": "Road", "price": 41999, "stock": 10,
     "image_url": "https://images.unsplash.com/photo-1532298229144-0ec0c57515c7",
     "description": "Entry-level road bike, great for daily commuting."},
    {"name": "VoltRide E-Cruiser", "category": "Electric", "price": 89999, "stock": 0,
     "is_featured": True,
     "image_url": "https://images.unsplash.com/photo-1558981806-ec527fa84995",
     "description": "Electric bike with a 60km range per charge."},
    {"name": "VoltRide E-Commuter", "category": "Electric", "price": 76999, "stock": 4,
     "image_url": "https://images.unsplash.com/photo-1571068316344-75bc76f77890",
     "description": "Compact e-bike designed for city commuting."},
    {"name": "Junior Explorer 16\"", "category": "Kids", "price": 8999, "stock": 15,
     "image_url": "https://images.unsplash.com/photo-1507035895480-2b3156c31fc8",
     "description": "A sturdy, safe first bike for children aged 4-7."},
]


class Command(BaseCommand):
    help = "Populate the database with demo categories and bikes."

    def handle(self, *args, **options):
        category_objs = {}
        for name in CATEGORIES:
            category, created = Category.objects.get_or_create(name=name)
            category_objs[name] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created category: {name}"))

        for data in BIKES:
            category_name = data.pop("category")
            bike, created = Bike.objects.get_or_create(
                name=data["name"],
                defaults={**data, "category": category_objs[category_name]},
            )
            data["category"] = category_name  # restore for idempotent re-runs
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created bike: {bike.name}"))
            else:
                self.stdout.write(f"Already exists: {bike.name}")

        self.stdout.write(self.style.SUCCESS("Seeding complete."))
