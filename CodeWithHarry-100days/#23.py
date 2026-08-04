# List method in python.
# append()	Adds an element at the end of the list
# clear()	Removes all the elements from the list
# copy()	Returns a copy of the list
# count()	Returns the number of elements with the specified value
# extend()	Add the elements of a list (or any iterable), to the end of the current list
# index()	Returns the index of the first element with the specified value
# insert()	Adds an element at the specified position
# pop()	Removes the element at the specified position
# remove()	Removes the first item with the specified value
# reverse()	Reverses the order of the list
# sort()	Sorts the list

l = [ 8 , 3 , 6  , 2 , 1 , 7]

l.append(4)
print(l) #Output: [ 8 , 3 , 6  , 2 , 1 , 7, 4]

print(l) 
l.sort()#Output: [ 1 , 2 , 3 , 4 , 6 , 7 , 8]

l.sort(reverse=True)
print(l) # Output: [ 8 , 7 , 6 , 4 , 3 , 2 , 1]

print(l.reverse()) #Output: [ 8 , 7 , 6 , 4 , 3 , 2 , 1]

print(l.index(1)) # Output: 1

m = l
m[0] = 0
print(l) #Output:  [ 0 , 3 , 6  , 2 , 1 , 7]

m = l.copy()
m[0] = 0
print(l) #Output: [ 8 , 3 , 6  , 2 , 1 , 7]

l.insert(1 , 99)
print(l) #Output: [ 8 , 99 , 6  , 2 , 1 , 7]

m = [900 , 1000 ,1100]
l.extend(m)
print(l) #Output: [ 8 , 3 , 6  , 2 , 1 , 7  ,900 , 1000 ,1100]

