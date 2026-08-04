# Python calculator

operator = input("Enter an operator(+,-,*,/,%)")
a = int(input("Enter the firts number to calculate:  "))
b = int(input("Enter the second number to calculate:  "))
c = int(input("Enter the third number to calculate:  "))

if operator == "+":
    print(f"The sum of three numbers is,{a+b+c}" )
elif operator == "-":
    print(f"The subtraction of three numbers is,{a-b-c}" )
elif operator == "*":
    print(f"The multlipltication of three numbers is,{a*b*c}" )
elif operator == "/":
    print(f"The divide of three numbers is,{a/b/c}" )
elif operator == "%":
    print(f"The reminder of three numbers is,{a%b%c}" )
else:
    print("Youve entered worng details")