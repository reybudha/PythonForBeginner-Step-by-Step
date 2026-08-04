# Opertor Overloading in Python.
# Operator overloading in Python allows custom classes to redefine how built-in operators (like +, -, *, ==) behave for user-defined objects.  This is achieved by implementing special magic methods (dunder methods) within the class, enabling intuitive syntax such as obj1 + obj2 instead of obj1.add(obj2). 

class Vector:
    def __init__(self , i ,j,k):
        self.i = i
        self.j = j
        self.k = k

    def __str__(self):
        return f"{self.i }i + {self.j}j + {self.k}k"
    
    def __add__(self, x):
        return Vector(self.i + x.i, self.j + x.j , self.k+x.k)

v = Vector(3 , 5, 6)
print(v)

v2 = Vector(1,2,9)
print(v2)