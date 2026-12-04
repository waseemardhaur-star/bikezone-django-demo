"""
Project-level URL configuration.

TOPIC: urlpatterns is just a Python list. `include()` hands off every
request starting with a given prefix to another urls.py (the app's own),
which is how large projects stay organised as many small apps.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),          # TOPIC: Django admin, for free
    path("", include("shop.urls")),            # everything else -> our app
]
