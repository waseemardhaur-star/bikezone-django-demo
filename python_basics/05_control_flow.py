"""05 - Control flow: if/elif/else, for, while, break/continue."""

stock = 3

if stock == 0:
    print("Out of stock")
elif stock <= 3:
    print("Low stock -- order soon")
else:
    print("In stock")

# for loop over a list
bikes = ["Trailblazer X1", "Velocity Road Pro", "VoltRide E-Cruiser"]
for bike in bikes:
    print("Checking:", bike)

# for loop with index via enumerate()
for index, bike in enumerate(bikes, start=1):
    print(f"{index}. {bike}")

# while loop
countdown = 3
while countdown > 0:
    print("Launching in", countdown)
    countdown -= 1
print("Go!")

# break / continue
for bike in bikes:
    if "Road" in bike:
        continue           # skip this one, keep looping
    if "VoltRide" in bike:
        break               # stop the loop entirely
    print("Still checking:", bike)
