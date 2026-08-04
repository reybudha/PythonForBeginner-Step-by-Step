# Hybrid and Hierarchical Inheritance in Python.

# Example of Hybrid Inheritance 
class BaseClass:
    pass

class Derived1(BaseClass):
    pass

class Derived2(BaseClass):
    pass

class Derived(Derived1, Derived2):
    pass

# Hierarchical Inheritance
class BaseClass:
    pass

class D1(BaseClass):
    pass

class D2(BaseClass):
    pass

class D3(D1):
    pass