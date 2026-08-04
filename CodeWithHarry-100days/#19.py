# break and continue in Python.
# he break statement in Python is a control flow keyword used to immediately terminate the current loop (either for or while) and transfer execution to the first line of code following the loop block.  It is typically employed within a conditional if statement to exit early when a specific condition is met, such as finding a target item in a search or handling an error. 

for i in range(12):
    if(i==10):
        print("Skip the iteration")
        continue
    print("5 X ", i , "=", 5*i)

print("loops ko chorar nikal gaye")

for i in range(12):
    if(i==10):
        print("Skip the iteration")
        break
    print("5 X ", i , "=", 5*i)

print("loops ko chorar nikal gaye")

# Continue skips the iteraion
# Break loop the brak and goes outsite the loop