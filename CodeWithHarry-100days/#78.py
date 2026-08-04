# Single Inheritance.

#Single inheritance in Python is a fundamental Object-Oriented Programming concept where a child class (derived class) inherits attributes and methods from a single parent class (base class).  This mechanism promotes code reusability and allows the child class to extend or override parent functionality while maintaining a clear hierarchical structure. 

# To implement single inheritance, the parent class name is placed in parentheses after the child class definition. The child class can access all public and protected members of the parent class and may also define its own unique methods.

# We use single inheritance in all previous practice.

class Animal:
    def __init__(self , name, species):
        self.name = name
        self.species = species

    def make_sound(self):
        print('Sound made by the animal')


#Other:

class Dog(Animal):
    def __init__(self, name, breed):
        Animal.__init__(self, name, species="Dog")
        self.breed = breed

    def make_sound(self):
        print('Bark')

d = Dog("Dog","Goggerman")
d.make_sound()

a = Animal("Dog","Dogg")
a.make_sound()

# Quick Quiz: Implement a Cat class by using the animal class. Add some methods specific to cat
