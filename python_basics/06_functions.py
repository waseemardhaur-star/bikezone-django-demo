"""06 - Functions: def, default args, *args / **kwargs, lambda."""


def apply_discount(price, percent=10):
    """Default argument: percent is optional, defaults to 10."""
    return price - (price * percent / 100)


print(apply_discount(50000))        # uses default percent=10
print(apply_discount(50000, 20))    # overrides it


def total_price(*prices):
    """*args collects any number of positional arguments into a tuple."""
    return sum(prices)


print(total_price(45000, 68999, 8999))


def describe_bike(**details):
    """**kwargs collects keyword arguments into a dict."""
    for key, value in details.items():
        print(f"  {key}: {value}")


describe_bike(name="Trailblazer X1", price=54999, category="Mountain")


def book_test_ride(bike, date, notes=""):
    return f"Test ride booked for {bike} on {date}." + (f" Note: {notes}" if notes else "")


print(book_test_ride("Velocity Road Pro", "2026-12-10"))
print(book_test_ride(bike="Junior Explorer", date="2026-12-12", notes="Bring helmet"))

# lambda -- a small, anonymous, one-expression function.
square = lambda x: x * x
print(square(5))

# Very common real use: as the `key=` for sorting.
bikes = [
    {"name": "Trailblazer X1", "price": 54999},
    {"name": "Junior Explorer", "price": 8999},
    {"name": "Velocity Road Pro", "price": 68999},
]
by_price = sorted(bikes, key=lambda b: b["price"])
print([b["name"] for b in by_price])
