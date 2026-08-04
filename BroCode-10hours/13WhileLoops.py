# while loop : execute some code WHILE some condition remains true.

name = input("Enter ur name:  ")

while name == "": #(run command until the condition remains true)
    print("you didnt enter ur name") 
    name = input("Enter ur name:  ")
print(f"Hello {name}")

# another example

age = int(input("Enter ur age:  "))

while age=="":
    print("u dint enter ur age ")
    age = int(input("Enter ur name"))

print(f"ur age is {age}")

# another expample

food = input("Enter a food you like (q to quit): ")

while not food == "q":
    print(f"You like {food}")
    food = input("Enter another food u like (q to quite):  ")

print("bye")

# another eg

num = int(input("Enter a no between 1 - 10: "))

while num < 1 or num > 10:
    print(f"{num} is not vaild")
    num = int(input("Enter a no between 1 - 10: "))

print(f"Your number if {num}")