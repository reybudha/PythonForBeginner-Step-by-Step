# If Else Conditional Statements in Python.


condition = 9
if condition:
    # code to execute if condition is True
    pass
else:
    # code to execute if condition is False
    pass   


a = int(input("Enter ur age : "))
print ("Your age is ", a)
# Conditional operators
# > , < , >= , <= , == , !=
# print(a>18)
# print(a<=18)
# print(a==18)
# print(a!=18)

if a > 18:
    print("you can drive")

else:
    print("You cant drive")

#another

score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(grade) # Output: B   

#Another.

x = 1
total = 0

# start of the if statement
if x != 0:
    total += x
    print(total)  
# end of the if statement

print("This is always executed.")


# if condition:
     # body of if statement
# else:
     # body of else statement


#another

number = 5

# outer if statement
if number >= 0:
    # inner if statement
    if number == 0:
      print('Number is 0')
    
    # inner else statement
    else:
        print('Number is positive')

# outer else statement
else:
    print('Number is negative')