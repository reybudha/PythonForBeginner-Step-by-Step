weight1 = float(input("Enter your weight:  "))
unit = input("Kilograms or Pounds:(K or P or L)")

if unit == "K":
    print(f"Your weight in Pounds is: {weight1 / float(2.204623)}")
elif unit == "P":
    print(f"Your weight in Kilograms is: {weight1 * float(2.204623)}")
else:
    print(f"{weight1} is not valid ")

print

