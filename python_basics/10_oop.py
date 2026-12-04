"""
10 - Object-Oriented Programming: classes, __init__, inheritance, super(),
@property, @staticmethod, @classmethod, dunder methods.

Compare every concept here to shop/models.py -- Django models are just
regular Python classes with extra field-descriptor machinery bolted on.
"""


class Vehicle:
    """Base class."""

    wheels = 2  # class attribute -- shared by all instances unless overridden

    def __init__(self, name, price):
        # Instance attributes -- unique per object.
        self.name = name
        self._price = price   # leading underscore = "treat as private by convention"

    def describe(self):
        return f"{self.name} (Rs. {self._price})"

    def __str__(self):
        # Controls what print(vehicle) / str(vehicle) shows.
        return self.describe()

    def __eq__(self, other):
        # Controls what `==` does between two Vehicle instances.
        return isinstance(other, Vehicle) and self.name == other.name

    @property
    def price(self):
        # TOPIC: @property -- read self.price like an attribute, but it
        # actually runs this method (encapsulation: controlled access to _price).
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price can't be negative")
        self._price = value

    @staticmethod
    def is_valid_name(name):
        # Doesn't need `self` or the class -- just a utility grouped here.
        return bool(name) and len(name) <= 120

    @classmethod
    def from_dict(cls, data):
        # Alternative constructor -- receives the class itself as `cls`.
        # **data unpacks the dict as keyword arguments, so this works for
        # Vehicle (name, price) AND Bike (name, price, category) alike.
        return cls(**data)


class Bike(Vehicle):
    """TOPIC: inheritance -- Bike IS-A Vehicle, reuses describe()/__str__."""

    wheels = 2  # overrides the base class attribute (same value here, for clarity)

    def __init__(self, name, price, category):
        super().__init__(name, price)  # delegate to the parent constructor
        self.category = category

    def describe(self):
        # TOPIC: method overriding -- same method name, different behaviour.
        base_description = super().describe()  # reuse the parent's version too
        return f"{base_description} - {self.category}"


class ElectricBike(Bike):
    """A second level of inheritance, with its own extra behaviour."""

    def __init__(self, name, price, category, battery_km):
        super().__init__(name, price, category)
        self.battery_km = battery_km

    def describe(self):
        return f"{super().describe()} - {self.battery_km}km range"


if __name__ == "__main__":
    bike = Bike("Trailblazer X1", 54999, "Mountain")
    e_bike = ElectricBike("VoltRide E-Cruiser", 89999, "Electric", 60)

    print(bike)                 # uses __str__ -> describe()
    print(e_bike)
    print(bike.price)           # uses the @property getter
    bike.price = 49999          # uses the @property setter
    print(bike.price)

    print(Vehicle.is_valid_name("Trailblazer X1"))     # static method
    built = Bike.from_dict({"name": "Junior Explorer", "price": 8999, "category": "Kids"})
    print(built.describe())
    print(bike == Bike("Trailblazer X1", 0, "x"))        # uses __eq__
