# Static Menthods in Pyton.

#Static method in Python are methods that belongs to a class rather than an intance of the class.

class Maths:
    def __init__(self,num):
        self.num = num

    def addtonum(self , n):
        self.num = self.num + n

    @staticmethod
    def add (a,b):
        return a + b

a = Maths(5)
print(a.num)

a.addtonum(6)
print(a.num)

result = Maths.add(7,6)

    
