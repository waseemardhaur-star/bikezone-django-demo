#!/usr/bin/env python
"""Django's command-line utility for administrative tasks.

TOPIC: every Django project has this file. It's the entry point for
`python manage.py runserver`, `migrate`, `makemigrations`, `createsuperuser`,
`collectstatic`, and any custom management command (see shop/management/).
"""
import os
import sys


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bikezone.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
