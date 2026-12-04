"""
TOPIC: writing your own decorator (see python_basics/11_decorators_generators.py
for the plain-Python version). Django ships login_required, permission_required,
etc. -- this is a small custom one in the same spirit, logging who accessed
a view and when.
"""
import functools
from datetime import datetime


def log_view_access(view_func):
    @functools.wraps(view_func)  # preserves the wrapped view's name/docstring
    def wrapper(request, *args, **kwargs):
        who = request.user if request.user.is_authenticated else "anonymous"
        print(f"[{datetime.now():%H:%M:%S}] {who} accessed {view_func.__name__}")
        return view_func(request, *args, **kwargs)

    return wrapper
