# #dir, __dict__ and help method in python.

# # We must look into str() , __dict__() and help() attribute/methods in python. They make it easy for us to understand how classes resssolve various functions and executes code. in python, there are three built-in functoins that are commonly used to get information and objects: dir(), dict, and help().

# the dir() method:

x = [1,2,3]
print(dir(x)) # what is in this list
print(x.__add__) #what is in that __add__ in list.

x = (1,2,3)
print(dir(x)) # what is in the tuple

# the __dict__ method:
class Person:
    def __init__(self, name , age):
        self.name = name 
        self.age = age
        self.version = 1

p=Person('John', 25)
print(p.__dict__)

# the help method 

print(help(Person)) # it tells how code works used in the person class.
