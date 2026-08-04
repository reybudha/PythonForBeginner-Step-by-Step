# Decorator = A function extends the behavior of another function
#             w/o modifying the base function 
#             Pass the base function as an argument to the decorator

def add_sprinklers(func):
    def wrapper(*args , **kwargs):
        print("*You can sprincles")
        func(*args , **kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args , **kwargs):
        print("You add fudge")
        func(*args , **kwargs)
    return wrapper

@add_sprinklers
@add_fudge
def get_ice_cream(flavor):
    print(f"Here is your {flavor} ice cream")

get_ice_cream("vanilla")