# Recursion in Python .
# Recursion in Python is a technique where a function calls itself to solve a problem by breaking it down into smaller, similar subproblems.  Every recursive function requires two essential components: a base case that stops the recursion and a recursive case that calls the function with modified parameters to progress toward that base case.

def factorial(n):
    # Base case: factorial of 0 or 1 is 1
    if n == 0 or n == 1:
        return 1
    # Recursive case: n * factorial of (n-1)
    else:
        return n * factorial(n - 1)

print(factorial(5))  # Output: 120   

def fibonacci(n):
    # Base cases: F(0) = 0, F(1) = 1
    if n <= 1:
        return n
    # Recursive case: F(n) = F(n-1) + F(n-2)
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Example: Print the first 10 Fibonacci numbers
for i in range(10):
    print(fibonacci(i), end=" ")
# Output: 0 1 1 2 3 5 8 13 21 34   