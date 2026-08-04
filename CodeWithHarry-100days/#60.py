# Getters and Setters in Python.
# Getters
# Gettters in Python are method that are used to access the value of objects properties.
#  They are used to return the value of a specific property, and are typically defined using the @properly decorator .
#  Here is an example of a simple class with a getter method

class Myclass:
    def __init__(self, value):
        self._value = value

    def show(self):
        print(f"Value is {self._value}")

    @property
    def ten_value(self):
        return 10* self._value
    
    @ten_value.setter
    def ten_value(self, new_value):
        self._value = new_value/10

obj = Myclass(10)
obj.tenvalue = 67
print(obj.ten_value)
obj.show()

#OR 

class Person:
    def __init__(self, age):
        self._age = age  # Private attribute

    @property
    def age(self):
        """Getter: Returns the age."""
        return self._age

    @age.setter
    def age(self, value):
        """Setter: Validates age before setting."""
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

# Usage
p = Person(25)
print(p.age)       # Output: 25 (calls getter)
p.age = 30         # Calls setter
print(p.age)       # Output: 30   


#Key Benefits
#Validation: Setters can check values (e.g., ensuring a bank balance is not negative) before assignment. 
#Encapsulation: Private attributes (prefixed with _ or __) are protected from direct external modification. 
#Read-Only Properties: You can define a getter without a setter to create immutable attributes. 
#Refactoring Safety: You can start with public attributes and later add @property logic without changing the code that uses the class. 