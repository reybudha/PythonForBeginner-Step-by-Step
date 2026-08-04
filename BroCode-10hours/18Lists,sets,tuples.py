# Collection = single "variable" used to store multiple values
# Lists = [] ordered and changeable. Duplicares OK
# Set   = {} unordered and immutable, but Add/Remove OK. No duplicates
# Tuple = () ordered and unchangeable. Duplicates OK. FASTER


# LISTS

fruits = ["apple","orange","banana","cocunut"]
print(dir(fruits)) # dir means it lists all methods we can use in this
print(help(fruits))
print(len(fruits))  
print(fruits)
print(fruits[0])
print(fruits[0:3])
print(fruits[::3])
print(fruits[::-1])

print("apple" in fruits) # Output : True
print("pineapple" in fruits) # Output : False

fruits[0] = "pineapple"
fruits.append("pinneapple") # it will add pineaple in last location 
fruits.remove("apple")
fruits.insert(0, "pineapple")
fruits.sort() #1
fruits.reverse() #2
fruits.clear()
print(fruits.index("apple"))
print(fruits.count("pineapple"))


for fruit in fruits:
    print(fruit)




# SET

fruits = {"apple","orange","banana","cocunut"}

print(dir(fruits))
print(help(fruits))
print(len(fruits))

# print(fruits[0]) # error bcz it is unorded as tolded in the answer.

fruits.add("pinrapple") #Add/Remove OK
fruits.remove("pinrapple")
fruits.pop()
fruits.clear()

for fruit in fruits:
    print(fruit)



# Tuple (it is faster)

fruits = ("apple","orange","banana","cocunut")

print(fruits.index("apple"))
print(fruits.count("coconut"))

for fruit in fruits:
    print(fruit)
