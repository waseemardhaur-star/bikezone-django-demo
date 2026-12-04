# Lecture map: topic → file

Use this as your outline. "Python" rows are standalone scripts to run
first; "Django" rows are the same idea doing real work in the app.

## Python fundamentals (`python_basics/`)

| # | Topic | File |
|---|---|---|
| 1 | Variables, data types, `type()`, casting, f-strings | `01_variables_and_types.py` |
| 2 | Arithmetic / comparison / logical / assignment operators | `02_operators.py` |
| 3 | Strings: slicing, methods, `join`/`split`, formatting | `03_strings.py` |
| 4 | Collections: list, tuple, set, dict, comprehensions | `04_collections.py` |
| 5 | Control flow: `if/elif/else`, `for`, `while`, `break`/`continue` | `05_control_flow.py` |
| 6 | Functions: defaults, `*args`/`**kwargs`, `lambda` | `06_functions.py` |
| 7 | Exceptions: `try/except/else/finally`, custom exceptions | `07_exceptions.py` |
| 8 | File I/O: `with open(...)`, text + JSON | `08_file_io.py` |
| 9 | Modules & packages: `import`, aliases, `__init__.py` | `09_modules.py` |
| 10 | OOP: classes, `__init__`, inheritance, `super()`, `@property`, `@staticmethod`/`@classmethod`, dunder methods | `10_oop.py` |
| 11 | Decorators & generators | `11_decorators_generators.py` |

## Django, topic by topic (`bikezone/`, `shop/`)

| Topic | Where |
|---|---|
| Project vs. app structure | `bikezone/` (project) vs `shop/` (app) |
| Settings as plain Python / env-based config | `bikezone/settings.py` |
| URL routing, `path()`, `include()`, named URLs, path converters | `bikezone/urls.py`, `shop/urls.py` |
| Function-based views (FBVs) | `shop/views.py` — `home`, `bike_list`, `bike_detail`, `contact`, `signup`, `profile`, `add_to_cart`, cart views |
| Class-based views (CBVs): `ListView`, `DetailView`, `CreateView` | `shop/views.py` — `CategoryBikeListView`, `BikeDetailView`, `BookTestRideView` |
| Models: fields, relationships, `Meta`, `__str__` | `shop/models.py` |
| Abstract base classes / inheritance in models | `shop/models.py` — `TimeStampedModel` |
| Custom model managers / querysets | `shop/models.py` — `BikeQuerySet` |
| `@property` on a model | `shop/models.py` — `Bike.average_rating`, `Bike.is_available` |
| Migrations (`makemigrations`/`migrate`) | explained in `README.md`, generated into `shop/migrations/` |
| Django Admin, `ModelAdmin`, inlines | `shop/admin.py` |
| ORM queries: `filter`, `exclude`, `get_or_create`, `Q` objects, `select_related`, `aggregate` | `shop/views.py`, `shop/management/commands/seed_data.py`, `shop/models.py` |
| Forms: `forms.Form` vs `forms.ModelForm`, custom `clean_<field>` | `shop/forms.py` |
| Templates: inheritance (`extends`/`block`), tags, filters, `{% url %}`, `{% static %}` | `shop/templates/shop/*.html` |
| Custom template tags & filters | `shop/templatetags/shop_extras.py` |
| Static files + WhiteNoise | `bikezone/settings.py` (`STATIC_*`, `STORAGES`), `shop/static/shop/css/style.css` |
| Context processors | `shop/context_processors.py`, wired in `bikezone/settings.py` |
| Middleware (custom) | `shop/middleware.py`, wired in `bikezone/settings.py` |
| Decorators (custom + built-in `@login_required`) | `shop/decorators.py`, used in `shop/views.py` |
| Authentication: signup/login/logout, `LoginRequiredMixin` | `shop/forms.py` (`SignUpForm`), `shop/urls.py`, `shop/views.py` |
| Sessions (shopping cart with no database model) | `shop/views.py` — `add_to_cart`, `cart_view`, `remove_from_cart` |
| Signals (`post_save`) | `shop/signals.py`, registered in `shop/apps.py` |
| Messages framework (flash messages) | used throughout `shop/views.py`, rendered in `shop/templates/shop/base.html` |
| Pagination | `shop/views.py` (`Paginator`), CBV `paginate_by` |
| Custom management commands | `shop/management/commands/seed_data.py` |
| Environment-based settings (dev vs. prod, `DATABASE_URL`) | `bikezone/settings.py`, `.env.example` |
| Deployment: GitHub, Neon, Vercel | `DEPLOY.md`, `vercel.json`, `build_files.sh` |
