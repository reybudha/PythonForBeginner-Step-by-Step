# Logical operators = evaluate maultiple coditions (or, and, not)
#                     or = at least one condition must be True
#                     and = both condition must be True
#                     not = inverts the conditions (not False, not true)


#  OR

temp = 25
is_raning = False

if temp > 35 or temp < 0 or is_raning:
    print("The outdoor evemt is cancelled")
else:
    print("The outdoor event is still scheduled")

# AND

temp = 0
is_sunny = False

if temp >= 28 and is_sunny:
    print("It is H0T Outside")
    print("It is SUNNY")
elif temp <= 0 and is_sunny:
    print("It is CLOD Outside")
    print("It is SUNNY")
elif temp > 28 > 0 and is_sunny:
    print("It is WARM Outside")
    print("It is SUNNY")
elif temp >= 28 and not is_sunny:
    print("It is H0T Outside")
    print("It is ClOUDY")
elif temp <= 0 and not is_sunny:
    print("It is COLD outside")
    print("It is ClOUDY")
elif 28 > temp > 0 and not is_sunny:
    print("It is WARM Outside")
    print("It is ClOUDY")