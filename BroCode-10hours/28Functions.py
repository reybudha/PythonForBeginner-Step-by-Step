# # 1.  function = A block of reusable code
# #            place () after the function name to invoke it

# # parentheses ()

# def happy_birthday(name, age):
#     print(f"Happy birthday to {name}! ")
#     print(f"You are {age} yrs old!")
#     print("Happy birthday to you! ")
#     print()

# happy_birthday("Bro", 20)
# happy_birthday("Steve", 40)

# def display_invoice(username, amount, due_date):
#     print(f"Hello {username}")
#     print(f"You bill of ${amount:.2f} id due: {due_date}")

# display_invoice("JoeSchmo", 100.01, "01/02")


# # 2. return = statement used to end a function
# #          and send a result back to the caller
# # The return statement in Python is used inside a function to exit the function and 
# # send a value back to the caller.  It allows the function's result 
# # to be stored in a variable or used in further computations. 


# def add(x, y):
#     z = x + y
#     return z


# def subtract(x, y):
#     z = x - y
#     return z


# def multiply(x, y):
#     z = x * y
#     return z


# def divide(x, y):
#     z = x / y
#     return z

# print(add(1, 2))
# print(subtract(1, 2))
# print(multiply(1, 2))
# print(divide(1, 2))

# More Complex

def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

full_name = create_name("spongebob", "squarepants")

print(full_name)