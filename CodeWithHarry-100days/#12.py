# String Slicing and Operations on string.

#  Length of a String

names = " Harry,Shubham"
print(names[0:8])
print(len(names))


#

fruit = "mango"
mangoLen = len(fruit)
print(mangoLen)
print(fruit[0:4])
print(fruit[:4])
print(fruit[1:-4])
print(fruit[:len(fruit)-3])
print(fruit[-1:len(fruit)-3])
print(fruit[-3,-1])