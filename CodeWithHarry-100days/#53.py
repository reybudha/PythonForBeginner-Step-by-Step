# Map filter and reduce

try:

     def cube(x):
        return x*x*x

        print(cube(2))

        list=[1,2,3,4,5,6,7,8,9]
        newl = []

# this is normal but
#or item in list:
#   newl.append(cube(item))

#we use this sortcut
        newl = list(map(cube,list))
        print(newl)

except Exception as e:
     print(e)

# Filter function

lists=[1,2,3,4,5,6,7,8,9,9,8,7,6,]

def filter_function(x):
    return x>4

newl = list(filter(filter_function, lists))
print(newl)


# A map function applies a function to that  is applied to each element in the iterable argument.
#filter(predicate, iterable )

l = [5,7,7,3,2]

newl = list(map(lambda x: x*2, l))
print(newl)

#Use same to reduce

from functools import reduce

nummber=[1,2,3,4,5]

reduces = reduce(lambda x,y :x + x, nummber )
print(reduces)

# OR

number = [1,2,3,4,5]

def sum_number(x,y):
    return(x+y)

sum = reduce(sum_number , number)
print(sum)