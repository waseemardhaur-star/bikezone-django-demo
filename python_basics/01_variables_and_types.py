"""
01 - Variables and data types.
Run me with:  python python_basics/01_variables_and_types.py
"""

# Variables -- no declaration keyword, just assign.
name = "BikeZone"          # str
year_founded = 2015        # int
rating = 4.8                # float
is_open = True               # bool
owner = None                  # NoneType -- "no value"

print(name, year_founded, rating, is_open, owner)

# type() tells you what you're holding.
print(type(name), type(year_founded), type(rating), type(is_open), type(owner))

# Python is dynamically typed: the same name can be re-bound to a new type.
value = 10
print(type(value))
value = "now I'm a string"
print(type(value))

# Type conversion (casting).
price_text = "54999"
price_number = int(price_text)
print(price_number + 1)

# f-strings -- the modern way to format text.
print(f"{name} was founded in {year_founded} and has a {rating}/5 rating.")
