# # Class Methods in Python 

# # Class methods are useful in several situations for expamples, you might want to create a factory method that creates instances of your class in a specific  way . 

# In Python, a class method is a method bound to the class itself rather than an instance, allowing it to access and modify class-level data or create alternative constructors.  It is defined using the @classmethod decorator and must take cls as its first parameter, which represents the class object.

class employee:
    company = 'Apple '

    def show(self):
        print(f'The name is {self.name} and company is {self.company}')

    @classmethod
    def changeCompany(cls , newCompany):
        cls.company = newCompany


e1 = employee()
e1.name = 'Harry'
e1.show()
e1.changeCompany('Tesla')
e1.show()
print(employee.company)
