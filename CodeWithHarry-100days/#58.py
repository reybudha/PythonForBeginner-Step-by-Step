# Constructors in Python.
# A costructor is a special method in a class used to create and initialize an object of a class. There are differrent types of constructors. 
#Syntax of Pyton Constructor
# def __init__(self):
    #initialization
# Types of Constructor in Python
 # 1. Parameterized Constructor
 # 2. Defult Constructor
# class hi():
#     name='ok'
#     occupation='ll'
#     salary='kk'

#     def info(self):
#         print(f'{self.name} is an {self.occupation }')
    

# a = hi()
# a.name = 'ok'
# a.occupation = 'ok'
# a.info()

# We can we in this into differnet form by constructor.

class Person:

    def __init__(self , n , o):
        self.name = n
        self.occ = o

    def ok(self):
        print(f'{self.name } is an {self.occ}')

a = Person("bishal " , "Hr")
b = Person('shuvam ', ' accountant ')
a.ok()
b.ok()
