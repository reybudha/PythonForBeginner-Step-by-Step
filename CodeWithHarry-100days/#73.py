# Magic/Dunder Methods in Pythons.
#Magic methods, also known as dunder methods (short for "double underscore"), are special methods in Python that start and end with double underscores (e.g., __init__, __str__).  They are not meant to be called directly by the user but are automatically invoked by the Python interpreter in response to specific actions or built-in operations. 

class employee:
    
    def __init__(self, name):
        self.name = name

    
    def __len__(self):
        i = 0 
        for c in self.name:
            i = i + 1
        return i
    
# e = employee
#  print(e.name)
# print(len(e))
    def __str__(self):
        print(f'The name of the employee is {self.name} str')

    def __repr__(self):
        return f"The name of the employee is(' {self.name} repr')"

    def __call__(self):
        print("hey i am good")

e = employee('harry')
print(str(e))
print(repr(e))
e()