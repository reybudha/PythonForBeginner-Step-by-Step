#Introduction to Lists in Python.
# Python lists are dynamic, mutable, and ordered collections that store multiple items in a single variable, allowing for mixed data types (e.g., integers, strings, booleans) and duplicate values.  They are defined using square brackets [] and utilize zero-based indexing for element access, where the first item is at index 0 and negative indices access elements from the end.
# 1. Lists are ordered collection of data itams.
# 2. They store multiple items in a single variable.
# 3. List items are seperated by commas and enclosed within square brackets[].
# 4 . Lists are changeable meaning we can alter them after creation.

#Example1:

marks = [34, 37, 45, "Harry", True ,  4  , 6 , 7  , 8]
#       [0]  [1] [2]   [3]     [4]   [5]  [6]  [7]  [8]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])


print(marks[-3]) # Negative index
print(marks[len(marks)-3]) # Positive index
print(marks[5-3]) # Positive index
print(marks[2]) # Positive inedex
print(marks[1:8]) #print 1 to 8 position.
print(marks[1:8:2]) #print 1 to 8 with gap of 2.



# Check whether an item in present in the list?

#1

if 34 in marks:
    print('yes')

else:
    print('no')

#2

colors = ["red", "green", "blue", "yellow", "green"]
if "yellow" in colors:
    print("yellow is present")
else:
    print("yellow is absent")


# List Comprehension.
# List comprehension are used for creating new lists from other iterables like lists, tuples distionaries and even in arrays and strings.

# Syntax:
# List = [Expession(item) for item in iterable if condition]
# Expression : It is the item which is being iterated.
# Iterable : It can be list, tuples, dictionaries, sets, and even in arrays and string.
# Condition : Condition checks if the item should be added to the new list or not.

# Eg:

lst = [ i for i in range(5)]
print(lst) # it prints [0, 1 , 2 , 3, 4]

lst = [ i*i for i in range(5)]
print(lst) # it prints [0, 1 , 4 , 9, 16]

lst = [ i*i for i in range(10) if i%2==0]
print(lst) # it prints [0, 4 , 16, 26 , 64]

numbers = [1, 2, 3]
result = ["even" if n % 2 == 0 else "odd" for n in numbers]
# Output: ['odd', 'even', 'odd']   

numbers = [1, 2, 3, 4, 5]
evens = [n for n in numbers if n % 2 == 0]
# Output: [2, 4]  

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist) 