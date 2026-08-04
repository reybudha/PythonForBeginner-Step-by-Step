#Typecasting = the process of coverting a variable from one data type to another
# str(), int(), float(), bool()

name = "Bro Code"
age = 25
gpa = 3.2
is_student = True

print(type(name))
print(type(gpa))
print(type(is_student))

gpa = int(gpa)
print(gpa)

age = float(age)
print(age)

age = str(age)
print(type(age))

name = bool(name)
print(name)
#when it is blank only it give false otherwise it give true.
