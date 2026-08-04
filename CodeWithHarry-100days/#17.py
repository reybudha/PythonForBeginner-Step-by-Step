# For loops in python:

# Loops in Python are control flow statements that execute a block of code repeatedly until a specific condition is met or all items in a sequence are processed.  The two primary types are For loops and While loops, each suited for different scenarios. 

# For loops iterate over a sequence (such as a list, tuple, string, or range) and are best used when the number of iterations is known.  They automatically move to the next item in the sequence, making them ideal for processing data structures like lists and dictionaries. For example

# Intro to Loops:
# There are two loops in python:
# 1. for loop
# 2. while loop

# 1. for loops are used when you have a block of code which you want to repeat a fixed number of times. The for-loop is always used in combination with an iterable object, like a list or a range

for x in range(0, 3):
    print("We're on time %d" % (x))

# 2 .
x = 1
while True:
    print("To infinity and beyond! We're getting close, on %d now!" % (x))
    x += 1

# Now CodewithHarry:

name = "nicetrydiddy"
for i in name:
    print(i)
    if(i == t):
        print("This is something spectial")


colors = ["Red", "Green" , "Blue", "Yellow"]
for color in colors:
    print(color)
    for i in color:
        print(i)



for i in range(9):
    print(i)


for i in range(1 , 99):
    print(i)

for i in range(1 ,12 ,3):
    print(i)