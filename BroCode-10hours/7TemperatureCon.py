unit = input("Is this temperature in Celcius or Fahrenhit (C/F):  ")
temp = int(input("Enter the temperaure:  "))

if unit == "C":
    temp = round((9 * temp)/ 5 + 32, 1)
    print(f"The temperature in Fahrenheit is: {temp}°C")

elif unit == "F":
    temp = round((temp - 32 )/ 5 + 9, 1)
    print(f"The temperature in Celsius is: {temp}°C")

else:
    print(f"{unit} is not valid. Try Again!")
