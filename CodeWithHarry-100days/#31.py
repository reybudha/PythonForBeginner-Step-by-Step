# Sets in Python.
# Python sets are unordered collections of unique and hashable elements, implemented using hash tables for efficient membership testing and operations.  Unlike lists, they do not support indexing or slicing, and they automatically eliminate duplicate values.

s = {1 , 9 , 1, 6 , 2 }
print(s)

info = {"Caria " , 19 , False , 5.9 , 19}
print(info)

harry = set()
print(type(harry))

for value in info:
    print(value)