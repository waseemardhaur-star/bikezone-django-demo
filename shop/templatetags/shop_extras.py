"""
TOPIC: custom template filters & tags. Loaded in a template with
{% load shop_extras %}, then used as {{ value|inr }} or {% stock_badge bike %}.
"""
from django import template

register = template.Library()


@register.filter
def inr(value):
    """Usage: {{ bike.price|inr }} -> "Rs. 45,999.00" """
    try:
        return f"Rs. {float(value):,.2f}"
    except (TypeError, ValueError):
        return value


@register.simple_tag
def stock_badge(bike):
    """Usage: {% stock_badge bike %} -> small HTML-ish label string."""
    if bike.stock == 0:
        return "Out of stock"
    if bike.stock <= 3:
        return f"Only {bike.stock} left"
    return "In stock"
