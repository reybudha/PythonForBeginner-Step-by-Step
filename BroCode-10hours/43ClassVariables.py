# Class variables = Shared among all instances of a class
#                   Defined outside the constructor 
#                   Allow you to share data among all objects created from that class

class Students:

    class_year = 2024  # class variable (shared by all instances)

    def __init__(self, name, age):  # instance variables
        self.name = name
        self.age = age

students1 = Students("Spongebob", 30)
students2 = Students("Rey", 45)

print(students1.name)         # Spongebob   (no parentheses!)
print(students1.age)          # 30
print(students1.class_year)   # 2024

class Students:
    class_year = 2024  # CLASS variable — shared by ALL students

    def __init__(self, name, age):
        self.name = name  # INSTANCE variable — unique to each student
        self.age = age    # INSTANCE variable — unique to each student

students1 = Students("Spongebob", 30)
students2 = Students("Rey", 45)

print(students1.name, students2.name)  # Spongebob Rey  (different!)
print(students1.class_year, students2.class_year)  # 2024 2024  (same!)

# Change the class variable — affects everyone who hasn't overridden it
Students.class_year = 2025
print(students1.class_year)  # 2025
print(students2.class_year)  # 2025

# But if you set it on one instance directly, it only affects that instance
students1.class_year = 2026
print(students1.class_year)  # 2026 (only this one changed)
print(students2.class_year)  # 2025 (unaffected)



class Students:

    class_year = 2024

    def __init__(self, name, age): # instances variable
        self.name = name
        self.age = age

students1 = Students("Spongebob", 30)
students2 = Students("Rey", 45)

students1.name
students1.age
students1.class_year

class Student:

    class_year = 2024
    num_student = 0

    def __init__(self, name, age): #Constructor
        self.name = name
        self.age = age
        Student.num_student += 1

student1 = Student("Spongebob", 30)
student2 = Student("Patrick", 35)
student3 = Student("Squidward", 55)
student4 = Student("Sandy", 27)

print(f"My graduating class of {Student.class_year} has {Student.num_student} students")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)