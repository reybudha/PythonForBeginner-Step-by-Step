# Dictionary Methods in Python.
#Core Methods
# clear(): Removes all elements from the dictionary. 
# copy(): Returns a shallow copy of the dictionary. 
# fromkeys(seq, value): Creates a new dictionary with keys from seq and values set to value (defaults to None). 
# get(key, default): Returns the value for key if it exists, otherwise returns default (or None) without raising an error. 
# items(): Returns a view object containing all key-value pairs as tuples. 
# keys(): Returns a view object containing all dictionary keys. 
# values(): Returns a view object containing all dictionary values. 
# pop(key, default): Removes the specified key and returns its value; raises KeyError if not found (unless default is provided). 
# popitem(): Removes and returns the last inserted key-value pair as a tuple (LIFO order). 
# setdefault(key, default): Returns the value for key if it exists; if not, inserts key with default value and returns it. 
# update(other): Updates the dictionary with key-value pairs from other (another dict or iterable), overwriting existing keys. 


ep1 = {122: 45, 123: 89, 567: 69, 670: 69}
ep2 = {222: 67, 566: 90, 899: 54, 455: 90}

ep1.update(ep2)
print(ep1)

ep1.clear() # iT clears all the data
print(ep1)

ep1.pop(122)
print(ep1)

del ep1["122"]#It delets only the 122 data of ep1
del  ep1#It delets all the data of ep1


