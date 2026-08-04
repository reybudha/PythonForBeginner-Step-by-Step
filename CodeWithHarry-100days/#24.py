# Tuples in Python

# In Python, a tuple is an immutable, ordered sequence of elements used to store fixed collections of data.  Unlike lists, which are mutable, tuples cannot be modified after creation, making them safer for data that should not change and allowing them to serve as dictionary keys or set members.

# tuples arent changeable like list.

tuplee = (1) # but this is a integer to make tuble
tupless = (1,) # we use 1 after atleast , 

tuples = (1 , 2, 55 , 44, 33 ,  "green" , True)
#tup[0] = 90 this is work bcz tupel cant be modifide unlike lists.
print(type(tuples), tuples)

print(tuples[0])
print(tuples[1])
print(tuples[2])

# Other functions is same like lists, like negative , positive index

print(tuples[-2])
print(tuples[2])

if 44 in tuples:
    print("yes 44 is present")
else:
    print("no")

tuple = tuples[1:4]
print(tuple)