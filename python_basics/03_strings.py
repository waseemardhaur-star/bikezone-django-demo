"""03 - Strings: slicing, methods, formatting."""

bike_name = "Trailblazer X1 Pro"

print(bike_name.upper())
print(bike_name.lower())
print(bike_name.replace("Pro", "Lite"))
print(bike_name.split(" "))        # -> list of words
print(len(bike_name))

# Slicing: string[start:stop:step]
print(bike_name[0:11])    # "Trailblazer"
print(bike_name[-3:])     # "Pro"
print(bike_name[::-1])    # reversed

# Membership test
print("X1" in bike_name)

# join -- opposite of split
words = ["Mountain", "Road", "Electric", "Kids"]
print(", ".join(words))

# f-strings with expressions and formatting
price = 72999.5
print(f"{bike_name} costs Rs. {price:,.2f}")
