# Instance variables vs CLass variables in Python. 
# IN Python, can be defined at the class level or the instance. Understanding the difference between these types of variable is crucuial for writing efficient and maintainable code.

# Class Variables.
# Class variables are defined at the class level and are shared among all instances of  the class . They are defined outside of any method and are usually used to store information that is common to all intances of the class. 

class Employee:
    companyName = 'Apple'
    noOfEmployees = 0

    def __init__(self, name):
        self.name = name
        self.raise_amount = 0.02
        Employee.noOfEmployees +=1

    def showDetails(self):
        print(f'The name of the Employee is {self.name} and the raise amount in {self.noOfEmployees} with {self.companyName} is {self.raise_amount}')

    
emp1 = Employee('harry')
emp1.raise_amount = 0.3
emp1.companyName = 'apple nepal'
emp1.showDetails()

emp2 = Employee('rohan')
emp2.showDetails()