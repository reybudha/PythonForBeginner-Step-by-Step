# Classes and Object in Python:
# A class is a blueprint of a tempalte for creating objects , providing initial values for state (member variables or attribute )
class person :
    name = "Bishal10"
    occupation ="Software enginner"
    salary = 400
    def info(self):
        print(f'{self.name} is an {self.occupation}') 

#a = Bishal
#print(a.name)
#OR 

#print(Bishal.name)
a = person  ( ) 
a.name = 'shuvam'
a.occupation = "Accountant"
a.info()

# Self parameter 
# The self paramater is a reference to the current intance of the class, and is used to acces variable that belongs to the class .
# It must be provided as the extra parameter inside the method definations.

b = person ()
b.name = 'bhaisap'
b.cccupation = 'noker'
b.info()

c=person()
c.info()