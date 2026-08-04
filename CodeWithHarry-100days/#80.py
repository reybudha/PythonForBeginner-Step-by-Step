# Multilevel Inheritance in Python

# Multilevel inheritance in Python occurs when a class inherits from a derived class, forming a chain of inheritance where features are passed down through multiple levels (e.g., Grandparent → Parent → Child).  This allows the final derived class to access methods and attributes from all ancestor classes in the hierarchy, promoting code reusability and cumulative specialization. 
# For example, if Class C inherits from Class B, which inherits from Class A, an object of Class C can use methods defined in both Class B and Class A. Python resolves method calls using the Method Resolution Order (MRO), searching for a method in the current class, then its immediate parent, and continuing up the chain until the method is found

# class Grandparent:
#     def fun1(self):
#         print("I am the Grandparent.")

# class Parent(Grandparent):
#     def fun2(self):
#         print("I am the Parent.")

# class Child(Parent):
#     def fun3(self):
#         print("I am the Child.")

# obj = Child()
# obj.fun1() # Output: I am the Grandparent.
# obj.fun2() # Output: I am the Parent.
# obj.fun3() # Output: I am the Child.

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Species: {self.species}")

class dog(Animal):
    def __init__(self, name, breed):
        Animal.__init__(self, name, species="dog")
        self.breed = breed

    def show_details(self):
        Animal.show_details(self)
        print(f"Breed: {self.breed}")

class GoldenRetriever(dog):
    def __init__(self, name, color):
        dog.__init__(self, name, breed="Golden Retriever")
        self.color = color

    def show_details(self):
        dog.show_details(self)
        print(f"Color: {self.color}")

#Object 

o = GoldenRetriever("rey","black")
o.show_details()
#says how this print works
print(GoldenRetriever.mro())