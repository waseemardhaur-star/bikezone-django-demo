"""
Django settings for the bikezone project (the "BikeZone" teaching app).

TOPIC: settings.py is one plain Python module. Everything here is just
Python: strings, lists, dicts, function calls (os.environ.get, Path / ...),
booleans, conditionals. There is no magic config-file language.

TOPIC: 12-factor config. We never hard-code secrets or the database
password. Everything environment-specific comes from environment
variables (loaded from a local .env file with python-dotenv in dev, and
from real environment variables set in the Vercel dashboard in prod).
This is exactly what lets the SAME codebase run against SQLite on your
laptop and Neon Postgres in production.
"""
from pathlib import Path
import os

import dj_database_url
from dotenv import load_dotenv

# TOPIC: Path objects (pathlib) -- modern, cross-platform way to build paths.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load variables from a .env file (if present) into os.environ.
# In production (Vercel) there is no .env file -- the variables are set
# directly in the project's Environment Variables settings instead.
load_dotenv(BASE_DIR / ".env")

# ---------------------------------------------------------------------------
# Core / security settings
# ---------------------------------------------------------------------------

# os.environ.get(key, default) -- TOPIC: dict-like access with a fallback.
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-insecure-secret-key-change-me")

# TOPIC: strings -> booleans. Environment variables are always strings,
# so "True"/"False" text has to be compared explicitly.
DEBUG = os.environ.get("DEBUG", "True") == "True"

# TOPIC: list comprehension, used to turn "host1,host2" into ["host1", "host2"].
ALLOWED_HOSTS = [
    h.strip()
    for h in os.environ.get("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
    if h.strip()
]
# Vercel preview/production domains are added automatically.
ALLOWED_HOSTS += [".vercel.app"]

CSRF_TRUSTED_ORIGINS = [
    o.strip()
    for o in os.environ.get("CSRF_TRUSTED_ORIGINS", "").split(",")
    if o.strip()
] + ["https://*.vercel.app"]

# ---------------------------------------------------------------------------
# Applications
# ---------------------------------------------------------------------------

# TOPIC: list of strings -- every reusable "app" (Django's own + ours) that
# is plugged into this project. Order matters for some apps (not here).
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",   # TOPIC: sessions framework (used by our cart)
    "django.contrib.messages",   # TOPIC: one-time "flash" messages framework
    "django.contrib.staticfiles",
    "shop",                      # our own app
]

# TOPIC: middleware -- a *list* (order matters!) of classes that every
# request passes through on the way in, and every response passes through
# on the way out, like a pipeline / chain of responsibility.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # serves static files in prod
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "shop.middleware.SimpleRequestLogMiddleware",  # our own custom middleware
]

ROOT_URLCONF = "bikezone.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Project-wide templates (404.html etc.) live in BASE_DIR/templates,
        # app templates live in shop/templates/shop/ and are found
        # automatically because APP_DIRS is True.
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # our own custom context processor -- adds `cart_count`
                # and `categories` to every template automatically.
                "shop.context_processors.cart_and_categories",
            ],
        },
    },
]

WSGI_APPLICATION = "bikezone.wsgi.application"

# ---------------------------------------------------------------------------
# Database
# TOPIC: one setting (DATABASE_URL) swaps SQLite (local) for Neon Postgres
# (production) with zero code changes anywhere else in the project.
#   Local default : sqlite:///db.sqlite3
#   Neon example  : postgresql://user:password@ep-xxxx.neon.tech/dbname?sslmode=require
# ---------------------------------------------------------------------------
DATABASE_URL = os.environ.get("DATABASE_URL", f"sqlite:///{BASE_DIR / 'db.sqlite3'}")

DATABASES = {
    "default": dj_database_url.parse(
        DATABASE_URL,
        conn_max_age=600,
        ssl_require="neon.tech" in DATABASE_URL,
    )
}

# ---------------------------------------------------------------------------
# Password validation
# TOPIC: AUTH_PASSWORD_VALIDATORS -- another plain list of dicts.
# ---------------------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LOGIN_URL = "shop:login"
LOGIN_REDIRECT_URL = "shop:home"
LOGOUT_REDIRECT_URL = "shop:home"

# ---------------------------------------------------------------------------
# Internationalization
# ---------------------------------------------------------------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

# ---------------------------------------------------------------------------
# Static files (CSS, JS) -- served by WhiteNoise in production so we don't
# need a separate static-file host. Run `python manage.py collectstatic`
# before deploying; it copies everything into STATIC_ROOT.
# ---------------------------------------------------------------------------
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "shop" / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
# In DEBUG (local demo) we use plain storage so `runserver` works without
# ever running collectstatic first. In production we switch to WhiteNoise's
# compressed+hashed storage (needs `collectstatic` to have been run).
STORAGES = {
    "staticfiles": {
        "BACKEND": (
            "django.contrib.staticfiles.storage.StaticFilesStorage"
            if DEBUG
            else "whitenoise.storage.CompressedManifestStaticFilesStorage"
        ),
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
