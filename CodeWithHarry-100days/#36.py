#Exception handiling 
#mean if our code have any problem insite handiling then the program automatically run other program.
a = input('Enter the number of table u want : ')
print(f'The table of {a} is : ')

try:
    for i in range(11):
        print(f'{int(a)} X {i} = {int(5) * i}')

except:
    print('error')


def average(x,y,z):
    return(x+y+z)/3

print(average(4,4,5))

#eg
try:
    def add(a,b):
        return a+b
    
except:
    print('error')