#input() = A function that prompts the user to enter data 
#returns the entered the data as a string.

name = input("What is ur name ")
age = input("How old are u ? : ")

print(f"hello  {name}! ")
print(f"You are {age} yrs old")

# Exercise 1 Rectangle Area calac

length =float(input("Enter the kength : "))
width = float(input("Enter the width : "))
area = length * width

print(f"The area is : {area}cm2")

# Exercise 2 Shopping cart

item = input("What item would you like to buy:  ")
price = float(input("What is the price: "))
quantity = int(input("How many would you like ? "))
total = price * quantity

print(f"You have bought {quantity} x {item}")
print(f"Your total is {total}")

# input() = A function that prompts the user to enter data 
#           Returns the enteres data as a string

name = input("What is your name ?: ")
age  = input("How old are u   ?: ")

age = int(age)
age = age + 1

print(f"Happy birthday tp u {name} : ")
print("HAPPY BIRTHDAY! ")
print(f"yOU R {age} yrs old : ")

# Madlibs game 
# word game where u create a story
# word game where you create a story 
# by filling in blanks with random words

adjective1 = input("Enter an adjecticve (description):  ")
noun1 = input("Enter the a noun (person, place, thing ): ")
adjective2 = input("Enter an adjecticve (description):  ")
verb1 = input("Enter a verb ending with 'ing'  : ")
adjective3 = input("Enter an adjecticve (description):  ")

print(f"Today I went to a {adjective1} zoo")
print(f"In an exahibit, I saw a {noun1}")
print(f"{noun1} was {adjective2} and {verb1}")
print(f"I was {adjective3}!")



