# Short hand if else statements:

a = 900
b = 1399
print('A') if a > b else print('=') if a == b else print('B')

c = 9 if a > b else 0
print(c)



#instead of this:
x=34

if x > 0:
    result = "Positive"
else:
    result = "Non-Positive"   

#we can use:

result = "Positive" if x > 0 else "Non-Positive"   