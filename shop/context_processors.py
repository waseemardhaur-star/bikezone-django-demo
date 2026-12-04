"""
TOPIC: context processors -- plain functions that take `request` and
return a dict. That dict gets merged into the context of EVERY template
rendered with a RequestContext, which is why base.html can show the cart
count and category list on every single page without each view passing
them in manually.
"""
from .models import Category


def cart_and_categories(request):
    # TOPIC: sessions -- request.session behaves like a dict that
    # persists between requests for the same visitor (cookie-backed).
    cart = request.session.get("cart", {})
    cart_count = sum(cart.values())  # TOPIC: dict.values() + sum()

    return {
        "cart_count": cart_count,
        "nav_categories": Category.objects.all(),
    }
