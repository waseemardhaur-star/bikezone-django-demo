"""
WSGI entrypoint. Vercel's Python builder looks for a module-level
callable named `app` (or `handler`), so we expose Django's WSGI
application under both names -- this is the file vercel.json points at.
"""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bikezone.settings")

application = get_wsgi_application()
app = application  # Vercel @vercel/python looks for `app`
