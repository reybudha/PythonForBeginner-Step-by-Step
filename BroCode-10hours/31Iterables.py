# Iterables = An object/collection that can return its elements one at a time,
#             allowing it to be iterated over in a loop
# list and tuple and set and dictonaries are iterable

numbers = [1, 2, 3, 4, 5]

print(type(numbers))

for number in reversed(numbers):
    print(number, end=" ")

#
numbers = (1, 2, 3, 4, 5)

print(type(numbers))

for number in reversed(numbers):
    print(number, end=" ")

#
numbers = {1, 2, 3, 4, 5}

print(type(numbers))

for number in numbers: # set are not rverseable
    print(number, end=" ")

#
numbers = {"A": 1, "B":2, "C":3} # only value iterable only if we use value

print(type(numbers))

for number in numbers:
    print(number, end=" ")

# OR 
numbers = {"A": 1, "B":2, "C":3}

print(type(numbers)) # 
for value in numbers.values(): # if value then we only need 1, 2 , 3
    print(value, end=" ")

#OR
numbers = {"A": 1, "B":2, "C":3}

print(type(numbers))
for key, value in numbers.values(): # if we aslo need "A" ,"B", "c" in answer.
    print(f"{key} = {value}")