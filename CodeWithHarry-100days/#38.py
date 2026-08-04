# Raising custom errors in Python.
# To raise custom errors in Python, you must first define a class that inherits from the built-in Exception class or one of its subclasses.  This allows you to create specific error types that provide meaningful, domain-specific feedback, improving code maintainability and clarity

class InvalidInputError(Exception):
     """Raised when input does not meet specific criteria."""
     def __init__(self, message="Invalid input detected"):
         self.message = message
         super().__init__(self.message)

def validate_age(age):
     if age < 0:
         raise InvalidInputError("Age cannot be negative.")
     elif age > 120:
         raise InvalidInputError("Age exceeds reasonable limits.")

try:
     validate_age(-5)
except InvalidInputError as e:
    print(e)

# Search in google for more information:
# raising cusstom error classes in python