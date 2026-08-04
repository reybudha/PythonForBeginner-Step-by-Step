# # Multiple Inheritance in Python.

# Multiple inheritance in Python allows a child class to inherit attributes and methods from more than one parent class, enabling the combination of behaviors from distinct classes.  For example, a Bat class can inherit from both Mammal and WingedAnimal.

class Employee:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"The name is {self.name}")

class Dancer:
    def __init__(self, dance):
        self.dance = dance

    def show(self):
        print(f"The dancer is{self.dance}")

class DancerEmployee(Employee, Dancer):
      def __init__(self, dance ,name):
        self.dance = dance
        self.name = name

o = DancerEmployee("Kathak","Shivani")
print(o.name)
print(o.dance)
o.show()
print(DancerEmployee.mro())
