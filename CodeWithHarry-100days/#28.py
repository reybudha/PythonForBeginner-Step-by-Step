# # f-strings in Python.
# f-strings (formatted string literals) are the modern, recommended method for string formatting in Python, introduced in version 3.6.  They are created by prefixing a string literal with the letter f or F, allowing variables and expressions to be embedded directly within curly braces {}. 

# Key Features
# Runtime Evaluation: Expressions inside {} are evaluated at runtime and replaced with their values. 
# Performance: f-strings are faster than older methods like % formatting or .format() because they are optimized by the Python interpreter. 
# Readability: They eliminate the need for separate argument lists, making code more concise and easier to read.

name = "Alice"
age = 30
# Embedding variables
print(f"Hello, {name}. You are {age} years old.")

# Embedding expressions
print(f"Next year you will be {age + 1}.")   

# Advanced Formatting
# f-strings support Python’s format mini-language for controlling alignment, precision, and data types within the braces. 

# Alignment: Use < (left), > (right), or ^ (center) followed by width.
print(f"|{name:<10}|") # Left-aligned in 10 chars

# Number Formatting: Specify type (e.g., d for integer, f for float) and precision.
pi = 3.14159
print(f"Pi is {pi:.2f}") # Outputs: Pi is 3.14

# Debugging (Python 3.8+): Use the = specifier to print both the variable name and its value.
print(f"{name=}") # Outputs: name='Alice'