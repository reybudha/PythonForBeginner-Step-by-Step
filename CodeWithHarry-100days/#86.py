# Walrus Operator in Python.
# The walrus operator (:=), formally known as the assignment expression, was introduced in Python 3.8.  It allows you to assign a value to a variable and return that value within a single expression, unlike the standard assignment operator (=) which is a statement and returns nothing

print(a:=False)

numbers = [ 1 ,2 , 3 , 4, 5]

while (n:= len(numbers)) > 0:
    print(numbers.pop)

# walrus operator :=

# new to Python 3.8
# assignment expression aka walrus operator
# assigns values to variables as part of a larger expression

# happy = True
# print(happy)

# print(happy := True)
# Without Walrus
foods = list()
while True:
     food = input("What food do you like?: ")
     if food == "quit":
      break
foods.append(food)

# With walrus
foods = list()
while (food := input("What food do you like?: ")) != "quit":
    foods.append(food)