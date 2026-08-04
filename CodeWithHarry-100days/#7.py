# Exercise 1: Calculator using Python.

# Operator = + , - , * , /

# Pre-defined values
num1 = 10
num2 = 5
operator = "+"

# Calculation logic
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
    result = "Invalid operator"

# Print the result
print(f"{num1} {operator} {num2} = {result}")   