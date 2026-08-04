# Variable = A containnerr for a value (string, integer, float, boolean).
# A variable behaves as it it was the vaule it contains.

# Strings
first_name = "bro"
food = "pizza"
email = "brp@fake.com"

print(f"hello {first_name}")
print(f"You like{food}")
print(f"Your email is {email}")

#Integers

age = 25
quantity = 3

print(f"Your are {age} years old")
print(f"Your are buying{quantity} items")

#Folat
price = 10.99
GPA = 3.2
distance = 5.5

print(f"The price is ${price}")
print(f"Your GPA is{GPA}")
print(f"You ran{distance}")


#Boolean

is_student = True
for_sale = True

if is_student:
    print(f"Are u a student ")
else:
    print(f"You are Not a srtudet")


if for_sale:
    print("its for sale")
else:
    print("its not for sale")