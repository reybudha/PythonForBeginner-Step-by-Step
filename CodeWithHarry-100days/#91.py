# Generators in Python.

# Generators in Python are special functions that produce a sequence of values lazily (on-demand) using the yield keyword, rather than storing all values in memory at once like a standard list.  This makes them highly memory-efficient for handling large datasets, infinite sequences, or streaming data, as they suspend and resume execution state between yields.

def my_generator():
    for i in range(500):
        yield i

gen = my_generator()
#print(next(gen))
#print(next(gen))
#print(next(gen))
#print(next(gen))

for j in gen:
    print(j)