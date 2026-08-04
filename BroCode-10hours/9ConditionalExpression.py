# Conditional experssion = A one-line shortcut for he if-else statement (ternanry operator)
#                          Print or assign one of two values based on a condition
#                          X if codition else Y

num = 5
a = 6
b = 7
age = 25
tempurature = 30
user_role = "admin"
# print("Positive" if num > 0 else "Neagtive")
# result = "EVEN" if num % 2 == 0 else "ODD"
# max_num = a if a > b else b
# min_num = a if a < b else b
# status = "Adult" if age >= 18 else "Child"
# weather = "HOT" if tempurature > 20 else "COLD"
access_level = "FUll Access" if user_role == "admin" else "Limited access"

print(access_level)