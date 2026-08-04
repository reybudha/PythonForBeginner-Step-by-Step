# multiple inheritance = inherit from more than one parent class c(A,B)
#                        C(A,B)

# multiple inheritance = inherit from a parent which inherits from another parent
#                        C(B) <- B(A) <- A


#Multilevel
class Animal:
    def eat(self):
        print("This animal is eating")

class Dog(Animal):        # Dog inherits from Animal
    def bark(self):
        print("Woof!")

class Puppy(Dog):         # Puppy inherits from Dog (which inherits from Animal)
    def weep(self):
        print("Puppy is whining")

p = Puppy()
p.eat()   # from Animal (grandparent)
p.bark()  # from Dog (parent)
p.weep()  # from Puppy (itself)



class Animal:

    def __init__(self, name):
         self.name = name

    def eat(self):
            print(f"{self.name} is hunting")

    def sleep(self):
            print(f"{self.name} is sleeping")

class Prey(Animal):
    def flee(self):
        print("{self.name} is fleeing")
 
class Predator(Animal):
    def hunt(self):
        print("{self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey , Predator):
    pass

rabbit = Rabbit("Bugs")
hawk = Hawk("Tony")
fish = Fish("Nemo")

rabbit.eat()



# Multiple

class Father:
    def skills(self):
        print("Father: Can drive a car")

class Mother:
    def talents(self):
        print("Mother: Can cook well")

class Child(Father, Mother):   # inherits from BOTH
    def hobby(self):
        print("Child: Loves gaming")

c = Child()
c.skills()   # from Father
c.talents()  # from Mother
c.hobby()    # from Child itself




# Multilevel:                Multiple:
# Animal                     Father   Mother
#   ↓                           \      /
#  Dog                           Child
#   ↓                       (inherits from BOTH)
# Puppy


# Real-World-ish Example Combining Both

class Vehicle:
    def move(self):
        print("Vehicle can move")

class Electric:
    def charge(self):
        print("Can be charged with electricity")

class Car(Vehicle):              # multilevel step 1
    def drive(self):
        print("Car can drive on roads")

class ElectricCar(Car, Electric):  # multiple inheritance from Car + Electric
    def autopilot(self):
        print("ElectricCar has autopilot")

tesla = ElectricCar()
tesla.move()       # from Vehicle (grandparent, via Car)
tesla.drive()      # from Car (parent)
tesla.charge()     # from Electric (second parent)
tesla.autopilot()  # from ElectricCar itself