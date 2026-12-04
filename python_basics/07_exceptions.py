"""07 - Exception handling: try/except/else/finally, raise, custom exceptions."""


def get_bike_price(prices, bike_name):
    try:
        return prices[bike_name]
    except KeyError:
        print(f"'{bike_name}' isn't in the catalogue.")
        return None
    else:
        # Runs only if the try block did NOT raise.
        print("Lookup succeeded.")
    finally:
        # Always runs, error or not -- good for cleanup.
        print(f"Finished looking up '{bike_name}'.")


prices = {"Trailblazer X1": 54999, "Velocity Road Pro": 68999}
get_bike_price(prices, "Trailblazer X1")
get_bike_price(prices, "Unknown Bike")


# Catching multiple / specific exception types
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Both values must be numbers"


print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "two"))


# Custom exceptions -- subclass Exception for domain-specific errors.
class OutOfStockError(Exception):
    pass


def reserve_bike(stock):
    if stock <= 0:
        raise OutOfStockError("This bike is out of stock.")
    return "Reserved!"


try:
    reserve_bike(0)
except OutOfStockError as error:
    print("Booking failed:", error)
