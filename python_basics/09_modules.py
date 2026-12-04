"""09 - Modules & packages: import styles, and writing your own module.

This mirrors exactly what happens in the Django app: `from .models import
Bike` in shop/views.py is the same idea as the imports below, just across
files inside the `shop` package instead of the standard library.
"""
import math               # import the whole module, use math.sqrt(...)
from datetime import date  # import one name directly from a module
import os.path as osp      # import with an alias

print(math.sqrt(16))
print(date.today())
print(osp.basename(__file__))

# A "package" is just a folder with an __init__.py (see shop/__init__.py,
# shop/templatetags/__init__.py, shop/migrations/__init__.py in this repo).
# Importing shop.models works because shop/ is a package containing models.py.

if __name__ == "__main__":
    # TOPIC: this guard means "only run this block when the file is executed
    # directly (`python 09_modules.py`), not when it's imported elsewhere."
    print("Running 09_modules.py directly.")
