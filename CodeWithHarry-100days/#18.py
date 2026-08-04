# 2. While loop in python
# 2. Contrast the for statement with the ''while'' loop, used when a condition needs to be checked each iteration or to repeat a block of code forever

i = int(input("Enter the number "))
while (i<3):
    i = int(input("Enter the number "))
    print(i)
    i = i + 1

count = 5
while (count > 0):
    print(count)
    count = count -1
else:
    print("I an inside else")

# do while loop exectute one time either the looop is true or false 
# do{
#     loop body
# }while(condition);