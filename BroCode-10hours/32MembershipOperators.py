# Membership operator = used to test weather a value or variable is found
#                       in a sequence (string, list, tuple, set, or dictionary)
#                       1. in
#                       2. not in 

word = "APPLE"

letter = input("Guess a letter in the secert word:  ")

if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found")

# not in 

word = "ONION"

letter = input("Guess a letter in the secert word:  ")

if letter not in word:
    print(f"{letter} was not found")
else:
    print(f"There is a {letter}")

# another example

students = {"Spongebob","Patrick","Sandy"}



student = input("Enter the name of a student: ")

if student in students:
    print(f"{student} is a students")
else:
    print(f"{student} was not found")



students = {"Spongebob","Patrick","Sandy"}



student = input("Enter the name of a student: ")

if student not in students:
    print(f"{student} is a students")
else:
    print(f"{student} was not found")


grades = {"Sandy": "A",
          "Squidward":"B",
          "Spongebob":"C",
          "Patrick":"D"}

student= input("Enter the name of a student:  ")

if student in grades:
    print(f"{student}'s grade i {grades[student]}")
else:
    print(f"{student} was not found")


email = "ok@gmail.com"

if "@" in email and "." in email:
    print("Vaild email")
else:
    print("invalid email")