#Exercise 2 : Good Morning Sir.

import time

a = int(time.strftime("%H"))

if a >= 4 and  a <= 12:
    print("Good morning Sir its :", a)

elif a >= 12 and a <= 15:
    print("Good affternoon SIr its: ", a)

elif a >= 15 and a <= 20:
    print("Good night sir its:", a)

else:
    print("Good night sir its:", a)