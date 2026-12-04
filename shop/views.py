"""
TOPIC: views -- the "V" in Django's MTV pattern. A view is just a
function (or, for CBVs, a class) that takes a request and returns a
response. This file deliberately mixes function-based views (FBVs) and
class-based views (CBVs) so both styles are visible side by side.
"""
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import CreateView, DetailView, ListView

from .decorators import log_view_access
from .forms import ContactForm, ReviewForm, SignUpForm, TestRideBookingForm
from .models import Bike, Category, TestRideBooking

# ---------------------------------------------------------------------------
# Function-based views (FBVs)
# ---------------------------------------------------------------------------


def home(request):
    """TOPIC: FBV + ORM reads. featured()/in_stock() come from our
    custom BikeQuerySet (see models.py) and chain like built-in filters."""
    featured_bikes = Bike.objects.select_related("category").featured().in_stock()[:4]
    categories = Category.objects.all()
    return render(
        request,
        "shop/home.html",
        {"featured_bikes": featured_bikes, "categories": categories},
    )


def bike_list(request):
    """TOPIC: GET query params + Q objects for an OR search, plus
    pagination with Django's built-in Paginator."""
    bikes = Bike.objects.select_related("category").all()

    query = request.GET.get("q", "").strip()
    if query:
        # TOPIC: Q objects combine lookups with | (OR) / & (AND).
        bikes = bikes.filter(Q(name__icontains=query) | Q(description__icontains=query))

    category_slug = request.GET.get("category")
    if category_slug:
        bikes = bikes.filter(category__slug=category_slug)

    paginator = Paginator(bikes, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "shop/bike_list.html",
        {
            "page_obj": page_obj,
            "query": query,
            "categories": Category.objects.all(),
            "selected_category": category_slug,
        },
    )


@log_view_access
def bike_detail(request, slug):
    """TOPIC: @log_view_access is our own decorator from decorators.py,
    stacked on top of a normal FBV -- same idea as @login_required."""
    bike = get_object_or_404(Bike.objects.select_related("category"), slug=slug)
    reviews = bike.reviews.select_related("user")

    review_form = None
    if request.user.is_authenticated:
        already_reviewed = reviews.filter(user=request.user).exists()
        if not already_reviewed:
            review_form = ReviewForm()

    return render(
        request,
        "shop/bike_detail.html",
        {"bike": bike, "reviews": reviews, "review_form": review_form},
    )


@login_required  # Django's own decorator: redirects to LOGIN_URL if needed
def add_review(request, slug):
    bike = get_object_or_404(Bike, slug=slug)
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)  # don't hit the DB yet
            review.bike = bike
            review.user = request.user
            review.save()
            messages.success(request, "Thanks for your review!")
    return redirect("shop:bike_detail", slug=slug)


def add_to_cart(request, slug):
    """TOPIC: shopping cart stored entirely in the session -- no model
    needed. request.session is a dict-like object backed by a cookie +
    server-side store."""
    bike = get_object_or_404(Bike, slug=slug)
    cart = request.session.get("cart", {})
    cart[str(bike.id)] = cart.get(str(bike.id), 0) + 1
    request.session["cart"] = cart
    messages.success(request, f"Added {bike.name} to your cart.")
    return redirect("shop:bike_detail", slug=slug)


def remove_from_cart(request, bike_id):
    cart = request.session.get("cart", {})
    cart.pop(str(bike_id), None)
    request.session["cart"] = cart
    return redirect("shop:cart")


def cart_view(request):
    cart = request.session.get("cart", {})
    # TOPIC: dict comprehension + querying with __in to load all bikes in
    # one query instead of one query per cart line.
    bikes = {str(b.id): b for b in Bike.objects.filter(id__in=cart.keys())}

    lines = []
    total = 0
    for bike_id, quantity in cart.items():
        bike = bikes.get(bike_id)
        if not bike:
            continue
        subtotal = bike.price * quantity
        total += subtotal
        lines.append({"bike": bike, "quantity": quantity, "subtotal": subtotal})

    return render(request, "shop/cart.html", {"lines": lines, "total": total})


def contact(request):
    """TOPIC: a plain forms.Form (not tied to a model) -- useful for
    anything that isn't really "save a row", like a contact message."""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # In a real app you'd send an email / save a ticket here.
            messages.success(request, "Message sent -- we'll get back to you soon!")
            return redirect("shop:contact")
    else:
        form = ContactForm()
    return render(request, "shop/contact.html", {"form": form})


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # log the user in right after signup
            messages.success(request, f"Welcome, {user.username}!")
            return redirect("shop:home")
    else:
        form = SignUpForm()
    return render(request, "shop/signup.html", {"form": form})


@login_required
def profile(request):
    bookings = request.user.bookings.select_related("bike")
    return render(request, "shop/profile.html", {"bookings": bookings})


# ---------------------------------------------------------------------------
# Class-based views (CBVs) -- same job as some FBVs above, different style.
# Django's generic ListView/DetailView/CreateView provide get()/post()
# and a lot of boilerplate for free; we only override a couple of hooks.
# ---------------------------------------------------------------------------


class CategoryBikeListView(ListView):
    """TOPIC: ListView -- the CBV equivalent of bike_list() above, scoped
    to one category via the URL. Demonstrates get_queryset()/get_context_data()."""

    model = Bike
    template_name = "shop/category_bikes.html"
    context_object_name = "bikes"
    paginate_by = 6

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs["slug"])
        return Bike.objects.filter(category=self.category).select_related("category")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["category"] = self.category
        return context


class BikeDetailView(DetailView):
    """TOPIC: an alternative CBV implementation of bike_detail(), wired up
    on its own URL (/cbv/bikes/<slug>/) purely so both styles are visible."""

    model = Bike
    template_name = "shop/bike_detail.html"
    context_object_name = "bike"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["reviews"] = self.object.reviews.select_related("user")
        context["review_form"] = None
        return context


class BookTestRideView(LoginRequiredMixin, CreateView):
    """TOPIC: CreateView -- renders the ModelForm on GET and saves it on
    POST automatically. LoginRequiredMixin is the CBV equivalent of the
    @login_required decorator used elsewhere in this file."""

    model = TestRideBooking
    form_class = TestRideBookingForm
    template_name = "shop/booking_form.html"
    login_url = "shop:login"

    def dispatch(self, request, *args, **kwargs):
        self.bike = get_object_or_404(Bike, slug=kwargs["slug"])
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["bike"] = self.bike
        return context

    def form_valid(self, form):
        form.instance.bike = self.bike
        form.instance.user = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, "Test ride requested! We'll confirm by email.")
        return response

    def get_success_url(self):
        return self.bike.get_absolute_url()
