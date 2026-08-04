# Enumerate Function in python :
# The enumerate() function in Python is a built-in tool that adds a counter to an iterable (like lists, tuples, or strings) and returns it as an enumerate object.  This object is an iterator that yields tuples containing an index and the corresponding value from the original iterable, allowing you to track both position and content simultaneously without manual counter management.
marks = [12, 23, 23 ,78 , 98, 1 , 4]

# index = 0
# for mark in  marks:
#     print(marks)
#     if(index == 3):
#         print("harry, awesome!")
#         index +=1

# Or same things

for index, mark in enumerate(marks):
    print(mark)
    if(index == 3):
        print("Harry , awesome")