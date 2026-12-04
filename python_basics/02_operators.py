"""02 - Operators: arithmetic, comparison, logical, assignment."""

price = 50000
discount = 5000

# Arithmetic
print(price - discount)      # subtraction
print(price * 2)             # multiplication
print(price / 3)             # division -> always float
print(price // 3)            # floor division -> int
print(price % 3)             # modulo (remainder)
print(price ** 2)            # exponent

# Comparison -> always returns a bool
print(price > discount)
print(price == 50000)
print(price != 50000)

# Logical operators combine booleans
in_stock = True
is_featured = False
print(in_stock and is_featured)   # both must be True
print(in_stock or is_featured)    # at least one True
print(not is_featured)            # flips it

# Assignment operators
total = 0
total += price      # same as total = total + price
total -= discount
print(total)
