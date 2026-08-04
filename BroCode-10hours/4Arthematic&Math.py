friends = 5

friends = friends + 1
friends +=1

friends = friends - 2
friends -= 2

friends = friends * 3
friends *= 3

friends = friends / 2
friends /= 2

friends = friends ** 2
friends **=2

remainder = friends % 2

print(friends)

# Pratical

x = 3.14
y = 4
z = 5

# result = round(x)
# result = abs(y) #Absultue value mean how far y is from 0
#result = pow (4 , 3)
# result  = max(x, y, z)
# result  = min(x, y, z)


# print(result)




import math as m

print(m.pi)
print(m.e)
result = m.sqrt(x)
result = m.celi(x)
result = m.floor(x)


print(result)


# Execrise

radius = float(input("Enter the radius of a circle:  "))

circumference = 2 * m.pi * radius

print(f"The cirumference is: {round(circumference, 2)}cm")

# Again another
a = float(input("Enter the side A:  "))
b = float(input("Enter the side B:  "))

c = m.sqrt(pow(a , 2) + pow(b , 2))

print(f"Side C = {c}")
