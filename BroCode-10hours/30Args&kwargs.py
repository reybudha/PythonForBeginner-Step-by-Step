# # *args(arguments)(tuple) = allow you to pass multiple non-key arguments
# # **kwargs(keyword arguments)(dictonaries) = allow you to pass multiple keyword-arguments
# #            * unpacking operator
# #             1. positional, 2. defult, 3. keyword, 4. ARBITRARY

# # *args

# def example_function(a, b, *args, **kwargs):
#     # a and b are standard positional arguments
#     # args is a tuple of extra positional arguments
#     # kwargs is a dictionary of extra keyword arguments
#     print(f"Standard: a={a}, b={b}")
#     print(f"Args (tuple): {args}")
#     print(f"Kwargs (dict): {kwargs}")

# # Usage:
# example_function(1, 2, 3, 4, name="Alice", age=30)
# # # Output:
# # # Standard: a=1, b=2
# # # Args (tuple): (3, 4)
# # # Kwargs (dict): {'name': 'Alice', 'age': 30}   


# def add(*args): # we can change parameter args name but can't * 
#      total = 0
#      for arg in args:
#         total += arg
#      return total

# print(add(8,8))

# def display_name(*args):
#     for arg in args:
#         print(args, end=" ")

# display_name("Dr.", "Spongebob", "Harold", "Squarepants", "III")



# **kwargs.

def my_name(**kwargs):
    for key, vaule in kwargs.items():
        print(f"{key}: {vaule}")

my_name(name="rey", 
        classs ="12", 
        section ="yellow",
        address = "NY")

#Exercise

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    # for value in kwargs.values():
    #     print(value, end=" ")
    if 'apt' in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('pobox')}")
    else:
        print(f"{kwargs.get('street')}")

    print(f"{kwargs.get('city')} {kwargs.get('state')}", {kwargs.get('zip')})
            

shipping_label("Dr.","Spongebob", "Squarepants","III",
               street = "123 Fake st. ",
               pobox ='PO box #100',
               city='Detroit',
               state="MI",
               zip="54321")