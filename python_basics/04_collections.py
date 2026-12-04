"""04 - Collections: list, tuple, set, dict (+ comprehensions)."""

# LIST -- ordered, mutable, allows duplicates
categories = ["Mountain", "Road", "Electric"]
categories.append("Kids")
categories.remove("Road")
print(categories)
print(categories[0], categories[-1])

# TUPLE -- ordered, immutable. Good for fixed records.
coordinates = (12.9716, 77.5946)   # e.g. store latitude, longitude
lat, lng = coordinates              # unpacking
print(lat, lng)

# SET -- unordered, no duplicates. Good for membership tests / uniqueness.
tags = {"mountain", "trail", "mountain", "bike"}
print(tags)  # duplicate "mountain" collapses automatically

# DICT -- key/value pairs, like a model instance in JSON form.
bike = {
    "name": "Trailblazer X1",
    "price": 54999,
    "category": "Mountain",
    "in_stock": True,
}
print(bike["name"])
print(bike.get("color", "not specified"))   # .get() with a default
bike["stock_count"] = 8                      # add a new key
print(bike)

# Iterating a dict
for key, value in bike.items():
    print(key, "->", value)

# LIST COMPREHENSION -- build a new list from an existing iterable in one line
prices = [45000, 68999, 89999, 8999]
discounted = [p * 0.9 for p in prices]
expensive_only = [p for p in prices if p > 50000]
print(discounted)
print(expensive_only)

# DICT COMPREHENSION
price_by_index = {i: p for i, p in enumerate(prices)}
print(price_by_index)
