# Inheritance in python .
# When a class derives from another class. The child class will inherit all the public and protected and methods from the parent class . In addition, it can have its own properties and methods, this is called as inheritance.

class Employee:
    def __init__(self, name , id):
        self.name = name
        self.id = id

    def showDetails(self):
        print(f'the name of Employee: {self.id} is {self.name}')

class Programmer(Employee):
    def showLanguage(self):
        print("Ohio final boss")

e = Employee("Rey" , 13)
e.showDetails()

e2 = Programmer("Harry", 44)
e2.showDetails()
e2.showLanguage()

#Mean class program have all detail of employee class and in addition we also give other instructions


class green :
    def __init__(self , name ,section):
        self.name = name
        self.section = section

    def showgreen(self):
        print(f'The student name {self.name } is from {self.section}')

class ook(green):
    def greeen(self):
        print("ok coss")


a = green("maical" , "yellow")
a.showgreen()
