# Static methods = A method that belongs to a class rather than any object
#                  from that class (instance) 
#                  Usually used for general utility functions

#Instance methods = Best for operations on instances of the class (objects)
#Static methods = Best for utility fuctions that dont do not need access to class data

class Employee:

    def __init__(self, name, position):
        self.name = name
        self.position = position

    def get_info(self):
        return f"{self.name} = {self.position}"

    @staticmethod
    def is_valid_position(position):
        valid_position = ["Manager","Cashier","Cook","Janitor"]
        return position in valid_position

Employee1 = Employee("Eugune","Manager")
Employee2 = Employee("Squidward","Cashier")
Employee3 = Employee("Spongebob","Cook")


print(Employee.is_valid_position("Cook")) #Output : True
print(Employee1.get_info())
print(Employee2.get_info())
print(Employee3.get_info())
