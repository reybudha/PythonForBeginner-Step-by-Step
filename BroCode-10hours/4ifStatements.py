# if = Do some code only IF some condition is True
#      Else do something else


# With integer
age = int(input("Enter ur age: "))

if age >= 18:
    print("Your are now signed up")
elif age < 0:
    print("You havent been born yet! ")
elif age >= 100:
    print("You are too old to sign up")
else:
    print("You must be 18+ to sign up ")

# With string

response = input("Would you like food? (Y/N):  ")

if response == "Y":
    print("Have some Food")
else:
    print("No food for u")

# With Null

name = input("Enter you name:  ")

if name == "":
    print("You did not type in ur name!  ")

else:
    print(f"hell0 {name}")

# With boolean

for_sale = True

if for_sale:
    print("This item is for sale ")

else:
    print("This item is NOT for sale ")

# another boolean 

online = False

if online:
    print("The user is online")
else:
    print("The user is offline ")