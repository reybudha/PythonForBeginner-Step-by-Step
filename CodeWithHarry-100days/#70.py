# Class Methods as Alternative Constructors in Python.

class Employee:
    def __init__(self , name ,salary ):
        self.name = name
        self.salary = salary

    @classmethod
    def fromStr(cls,string):
        return cls(string.split('-')[0], string.split('-')[1])

    
e = Employee('Harry', 15000)
print(e.name)
print(e.salary)

#or easy method

string = 'John-1200'
# e2 = Employee(string.split('-')[0], string.split('-')[1])
e2 = Employee.fromStr(string)
print(e2.name)
print(e2.salary)
