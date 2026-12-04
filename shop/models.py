"""
Models = Python classes that Django maps onto database tables.

TOPIC: this whole file is a live example of OOP (classes, inheritance,
class attributes, instance methods, @property, dunder methods like
__str__) applied to something concrete -- see python_basics/10_oop.py
for the plain-Python version of the same ideas.
"""
from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    """TOPIC: abstract base class -- shared fields via inheritance so
    we don't repeat created_at/updated_at on every model below."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True  # no database table is created for this class itself


class Category(TimeStampedModel):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=90, unique=True, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def __str__(self):
        # TOPIC: dunder method -- controls what str(category) / {{ category }}
        # prints. Without this you'd see "Category object (1)" everywhere.
        return self.name

    def save(self, *args, **kwargs):
        # TOPIC: overriding a built-in method and calling super() to still
        # run the original behaviour -- classic OOP pattern.
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class BikeQuerySet(models.QuerySet):
    """TOPIC: custom QuerySet -- lets us chain our own filters just like
    Django's built-in .filter()/.exclude(), e.g. Bike.objects.in_stock()."""

    def in_stock(self):
        return self.filter(stock__gt=0)

    def featured(self):
        return self.filter(is_featured=True)


class Bike(TimeStampedModel):
    # TOPIC: model fields -- each one is itself an instance of a Field class.
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="bikes"
    )
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    # Plain URL instead of an uploaded file: serverless deployments (Vercel)
    # have a read-only / ephemeral filesystem, so we point at hosted images
    # rather than relying on Django to store uploads on disk.
    image_url = models.URLField(
        default="https://images.unsplash.com/photo-1485965120184-e220f721d03e"
    )
    stock = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)

    # TOPIC: attaching our custom QuerySet as the model's manager.
    objects = BikeQuerySet.as_manager()

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("shop:bike_detail", args=[self.slug])

    @property
    def average_rating(self):
        # TOPIC: @property -- call it like an attribute (bike.average_rating),
        # not a method (bike.average_rating()), even though it runs code
        # and does an aggregate query over the related reviews.
        result = self.reviews.aggregate(models.Avg("rating"))["rating__avg"]
        return round(result, 1) if result else None

    @property
    def is_available(self):
        return self.stock > 0


class Review(TimeStampedModel):
    RATING_CHOICES = [(i, f"{i} star{'s' if i != 1 else ''}") for i in range(1, 6)]

    bike = models.ForeignKey(Bike, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES)
    comment = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]
        unique_together = ("bike", "user")  # one review per user per bike

    def __str__(self):
        return f"{self.user} rated {self.bike} {self.rating}/5"


class TestRideBooking(TimeStampedModel):
    class Status(models.TextChoices):
        # TOPIC: TextChoices -- an Enum-backed way to define choices;
        # compare to python_basics/06_control_flow.py if/elif chains.
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        CANCELLED = "cancelled", "Cancelled"

    bike = models.ForeignKey(Bike, on_delete=models.CASCADE, related_name="bookings")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="bookings",
    )
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    preferred_date = models.DateField()
    message = models.TextField(blank=True)
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.PENDING
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} -> {self.bike} on {self.preferred_date}"


class Profile(models.Model):
    """TOPIC: OneToOneField -- extends the built-in User model without
    touching django.contrib.auth. Created automatically by a signal
    (see shop/signals.py) every time a new User is created."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Profile<{self.user.username}>"
