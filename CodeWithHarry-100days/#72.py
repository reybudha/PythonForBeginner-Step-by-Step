# Super keyword in Python.

#The super() keyword in Python is used to refer to the parent class. It is especially useful when a class inherits from multipe parent classes and you want to call a method from one of the parent classes.

class ParentClass:
    def parent_method(self):
        print('This is parent method. ')

class ChildClass(ParentClass):
    def parent_method(self):
        print('herry')
        super().parent_method()
    def child_method(self):
        print(f'This is the child method')
        super().parent_method()

child_object = ChildClass()
child_object.child_method()
child_object.parent_method()


# Other Example

# this is called super class 
class employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

# this is called sub-class
class Programmer:
    def __init__(self, name, id, lang):
        self.name = name
        # for dont repet code like this weve use super
        super().__init__(name, id)
        # self.id = id
        self.lang = lang

rohan = employee('Rohan das ', '10')
harry = Programmer('Hary','2345', 'Python')
print(harry.name)
print(harry.id)
print(harry.lang)

