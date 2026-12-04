"""
TOPIC: Django Admin -- a full CRUD interface generated from your models,
basically for free. We customise it a little with @admin.register and
ModelAdmin class attributes.
"""
from django.contrib import admin

from .models import Bike, Category, Profile, Review, TestRideBooking


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "created_at"]
    search_fields = ["name"]
    prepopulated_fields = {"slug": ("name",)}


class ReviewInline(admin.TabularInline):
    # TOPIC: inline admin -- edit related Reviews on the Bike's own page.
    model = Review
    extra = 0
    readonly_fields = ["user", "rating", "comment", "created_at"]
    can_delete = False


@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "stock", "is_featured", "is_available"]
    list_filter = ["category", "is_featured"]
    search_fields = ["name", "description"]
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ReviewInline]

    @admin.display(boolean=True)
    def is_available(self, bike):
        return bike.is_available


@admin.register(TestRideBooking)
class TestRideBookingAdmin(admin.ModelAdmin):
    list_display = ["full_name", "bike", "preferred_date", "status", "created_at"]
    list_filter = ["status"]
    search_fields = ["full_name", "email", "phone"]


admin.site.register(Review)
admin.site.register(Profile)

admin.site.site_header = "BikeZone Admin"
admin.site.site_title = "BikeZone Admin"
