#name = input("Enter your full name:  ")
# phone_number = input("Enter ur p.h no:  ")


# result=len(name)
# result = name.find(" ") #find the blank space
# result = name.rfind(" ") #find the blank space with r mean reverse
# name = name.capitalize()
# name = name.upper()
# name = name.lower()
# result = name.isdigit() # true when int, false when str
# result = name.isalpha() #is this statement contain sapace if then false o.w true
# result = phone_number.count("-")
# phone_number = phone_number.replace("-", " ")

# print(phone_number)

# To need all methods

# print(help(str))


# Pratical

# Validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

username = input("Enter ur username:  ")

if len(username) > 12:
    print("Your name cant be more than 12 characters")
elif not username.find(" ") == -1:
    print("Your username cant be contain space")
elif not username.isalpha():
    print("Your name cant conatain numbers")
else:
    print(f"Welcome {username}")