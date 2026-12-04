from django.apps import AppConfig


class ShopConfig(AppConfig):
    """TOPIC: every Django app has a config class (just a Python class
    with class attributes, like we cover in python_basics/10_oop.py)."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "shop"

    def ready(self):
        # TOPIC: signals must be imported somewhere so Python actually
        # runs the @receiver decorators in signals.py and registers them.
        # ready() is the documented place to do that.
        import shop.signals  # noqa: F401
