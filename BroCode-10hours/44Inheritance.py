# Inheritance = Allows a class to inherit attributes and methods from another class
#               Helps with code reusability and extensibility
#               Class Child(Parent)

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Dog(Animal):
    def speak(self):
        print("WOOF!")

class Cat(Animal):
    def speak(self):
        print("WOOF!")

class Mouse(Animal):
    def speak(self):
        print("WOOF!")

dog = Dog("Scooby")
cat = Cat("Garfield")
mouse = Mouse("Mickey")

mouse.speak()