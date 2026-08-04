# super() = Function used in a child class to call methods from a parent class (superclass).
#           Allows you to extend the functionality of the inherited methods

# class Super:
#     pass

# class Sub(Super):
#     pass


# super() in Python — Deep Dive

# super() lets a child class call methods from its parent class — most commonly the parent's __init__ — instead of rewriting that code from scratch.

class Animal:
    def __init__(self, name):
        self.name = name
        print(f"{self.name} is an animal")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)     # ✅ calls Animal's __init__ for us
        self.breed = breed
        print(f"{self.name} is a {self.breed}")

d = Dog("Rex", "Labrador")
# Rex is an animal
# Rex is a Labrador

class Circle:
    def __init__(self, color, filled, radius):
        self.color = color
        self.filled = filled
        self.radius = radius

class Square:
    pass

class Triangle:
    pass