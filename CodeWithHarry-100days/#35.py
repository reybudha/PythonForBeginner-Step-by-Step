# for loops with else in Python.

for i in range(2):
    print(i)

else:
    ('sorry no i ')

for i in range(6):
    print(i)
    if i == 4:
        break
# after break, it doesnt run else bcz break mean it stop loop not to execute else:
else:
    print("sorry no i")

#2

for x in range(5):
    print("iteration no {} in for loop" .format(x+1))
else:
    print("else block in loop")
print("Out of loop")