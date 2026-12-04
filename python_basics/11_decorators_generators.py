"""
11 - Decorators and generators.

Compare to shop/decorators.py (log_view_access) and the way Django's own
@login_required / @receiver decorators are used throughout the shop app.
"""
import functools


def log_calls(func):
    """A decorator: a function that takes a function and returns a new
    function wrapping it with extra behaviour -- no change to the
    original function's code required."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result

    return wrapper


@log_calls
def add_to_cart(bike_name, quantity=1):
    return f"Added {quantity}x {bike_name}"


add_to_cart("Trailblazer X1", quantity=2)


# A decorator that takes its OWN arguments (a decorator factory).
def require_min_stock(minimum):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(stock, *args, **kwargs):
            if stock < minimum:
                return f"Need at least {minimum} in stock."
            return func(stock, *args, **kwargs)
        return wrapper
    return decorator


@require_min_stock(5)
def bulk_order(stock, quantity):
    return f"Ordered {quantity} units."


print(bulk_order(2, 10))
print(bulk_order(10, 10))


# GENERATORS -- functions that `yield` values one at a time instead of
# building the whole list in memory. Useful for large catalogues/streams.
def bike_ids(start, end):
    current = start
    while current <= end:
        yield current
        current += 1


for bike_id in bike_ids(1, 5):
    print("Processing bike id:", bike_id)

# Generator expression -- like a list comprehension, but lazy.
squares = (n * n for n in range(5))
print(list(squares))
