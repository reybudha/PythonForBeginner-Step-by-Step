# Access Modifiders in Python
# Public Access Specifier in Python 
# anyone can access like down example
# All the variable and methods (member function ) in python are by defult public. Any instance in a class followed by the 'self' leywotd ie. self.var_name public accedded.

class Employee:
    def __init__(self, age, name ):
        self.age = age
        self.name = name

a = Employee(11 , 'ree')
print(a.name)
print(a.age)

# Private Access Modifier
# use by __ to lock and to access _classname_

class bishal:
    def __init__(self, love , address):
        self.love = love
        self.address = address

b = bishal( 'mia', 'lebenon')
print(b.love)
print(b.address)

