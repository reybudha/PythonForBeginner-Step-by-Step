# Local vs Global Variables in Python
# local variable is variable which is defined under the function and only accessible under that function not in outside of function.

x= 4 # It is Global variable.
print(x)

def hello():
    x = 5 # It is local variable 
    y = 1 
    print(f"The local variable is {x}")
    print("hello harry")

hello()
print(f"The global x is {x}")

 # perfect Example
x = 10 # global variable

# def my_function():
#   y = 5 # local variable
#   print(y)

# my_function()
# print(x)
# print(y) # this will cause an error because y is a local variable and is not accessible outside of the function


# To use ad local to Global.

x = 10 # global variable

# def my_function():
#   global x
#   x = 5 # this will change the value of the global variable x
#   y = 5 # local variable

# my_function()
# print(x) # prints 5
# print(y) # this will cause an error because y is a local variable and is not accessible outside of the function

