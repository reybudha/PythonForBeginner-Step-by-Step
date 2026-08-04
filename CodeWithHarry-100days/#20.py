#Functions in Python.
# A funcion is a block of code that perform a specific task whenever it is called.
# There are two typea of functions :
# 1. Built*in funcion(we dont define(def) them)
# 2. User-defines functions

# 1. These functions are defined and pre-coded in python.
# main(), max(), len(), sum(), type() Etc

#2. We can create functions to perform specific task as per our needs.
# def function_name(parameters):
#       pass

def average(a,b,c):
    average= a+b+c/3
    print(average)

average(1,2,3) # Output: 4.0




def greet():
    print("Hello, World!")

greet()  # Output: Hello, World!  




def add_numbers(num1, num2):
    return num1 + num2

result = add_numbers(5, 3)
print(result)  # Output: 8   



def power(base, exponent=2):
    return base ** exponent, base ** 3

squared, cubed = power(5)
print(squared, cubed)  # Output: 25 125   
