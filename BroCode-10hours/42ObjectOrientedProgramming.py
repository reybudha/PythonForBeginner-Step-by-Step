# Object = A "bundle" of related attributes (variables) and methods (fuctions)
#          Ex. phone, cup, book
#          You need a "class" to create many objects 

# class = (blueprint) used to design the structure and layout of an object

# OOP just means organizing your code around "things" (objects) that have properties (data) and behaviors (functions), instead of writing loose, scattered code.

# A class = the blueprint (e.g., the design plan for "Car")
# An object = the actual thing built from that blueprint (e.g., "my red class

class Car:
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You drive the {self.color} {self.model}")

    def stop(self):
        print(f"You stop the {self.color} {self.model}")

    def describe(self):
        print(f"{self.year} {self.color} {self.model}")

    
car1 = Car("Mustang", 2024, "red", False)
car2 = Car("Corvette", 2025, "blue", True)
car3 = Car("Charger", 2026, "yello", True)





car1.drive()
car2.drive()
car3.drive()

car1.stop()
car2.stop()
car3.stop()

car1.describe()
car2.describe()
car3.describe()


# EXAMPLE


class Dog:
    # Class Attribute (Shared by all dogs)
    species = "Canis familiaris"

    def __init__(self, name, age):
        # Instance Attributes (Unique to each dog)
        self.name = name
        self.age = age

    def description(self):
        return f"{self.name} is {self.age} years old."

# Creating Objects (Instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Milo", 5)

# Accessing Attributes
print(dog1.name)          # Output: Buddy (Instance Attribute)
print(dog2.species)       # Output: Canis familiaris (Class Attribute)
print(dog1.description()) # Output: Buddy is 3 years old.

# Modifying an Instance Attribute
dog1.age = 4
print(dog1.age)           # Output: 4

# Modifying a Class Attribute affects all instances
Dog.species = "Canis lupus familiaris"
print(dog2.species)       # Output: Canis lupus familiaris   