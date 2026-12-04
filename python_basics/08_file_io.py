"""08 - File I/O: open/read/write with context managers (`with`)."""
import json
import os

DEMO_DIR = os.path.dirname(__file__)
TEXT_FILE = os.path.join(DEMO_DIR, "_demo_output.txt")
JSON_FILE = os.path.join(DEMO_DIR, "_demo_bikes.json")

# "with" automatically closes the file for you, even if an error happens.
with open(TEXT_FILE, "w") as f:
    f.write("BikeZone catalogue export\n")
    f.write("Trailblazer X1 - Rs. 54999\n")

with open(TEXT_FILE, "r") as f:
    print(f.read())

# Reading line by line
with open(TEXT_FILE, "r") as f:
    for line in f:
        print("Line:", line.strip())

# JSON is just Python dicts/lists serialized to text -- same `with` pattern.
bikes = [
    {"name": "Trailblazer X1", "price": 54999},
    {"name": "Velocity Road Pro", "price": 68999},
]
with open(JSON_FILE, "w") as f:
    json.dump(bikes, f, indent=2)

with open(JSON_FILE, "r") as f:
    loaded = json.load(f)
print(loaded)

# Clean up the demo files we just created.
os.remove(TEXT_FILE)
os.remove(JSON_FILE)
