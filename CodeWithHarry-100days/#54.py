# 'is' vs '==' in python

a = 4
b = '4'

print(a is b)#exact location of object in memory 
print(a == b)#value

#now try

c = [1,2,3]
d = [1,2,3]

print(c is d)
print(c == d )