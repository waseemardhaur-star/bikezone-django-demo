"""
TOPIC: app-level URLConf + named URLs. `app_name = "shop"` lets templates
and views refer to these by name ({% url 'shop:bike_detail' bike.slug %}
/ reverse("shop:bike_detail", args=[...])) instead of hard-coded paths --
rename a path here and every reference updates automatically.
"""
from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = "shop"

urlpatterns = [
    path("", views.home, name="home"),
    path("bikes/", views.bike_list, name="bike_list"),
    # <slug:slug> is a path converter -- Django validates & captures the type.
    path("bikes/<slug:slug>/", views.bike_detail, name="bike_detail"),
    path("bikes/<slug:slug>/review/", views.add_review, name="add_review"),
    path("bikes/<slug:slug>/book/", views.BookTestRideView.as_view(), name="book_test_ride"),
    path("bikes/<slug:slug>/add-to-cart/", views.add_to_cart, name="add_to_cart"),
    path("category/<slug:slug>/", views.CategoryBikeListView.as_view(), name="category_bikes"),
    # Same bike detail page, implemented as a CBV -- for comparison.
    path("cbv/bikes/<slug:slug>/", views.BikeDetailView.as_view(), name="bike_detail_cbv"),
    path("cart/", views.cart_view, name="cart"),
    path("cart/remove/<int:bike_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("contact/", views.contact, name="contact"),
    path("profile/", views.profile, name="profile"),
    path("signup/", views.signup, name="signup"),
    # Django ships ready-made auth views -- we only supply the template.
    path("login/", auth_views.LoginView.as_view(template_name="shop/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
