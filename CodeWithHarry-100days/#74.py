# Method Overriding in Python
# Method overriding in Python allows a subclass to provide a specific implementation for a method that is already defined in its parent class, enabling runtime polymorphism.  To override a method, the child class must define a method with the exact same name and signature (parameters) as the parent class method. 

#When a method is called on an instance of the child class, Python executes the child’s version instead of the parent’s. If the child class needs to extend the parent’s logic rather than replace it entirely, it can use the super() function to call the parent’s implementation. This mechanism is fundamental to object-oriented programming in Python, allowing for code customization and reusability without modifying the original parent class


class Shape:
    def __init__(self,x , y):
        self.x = x
        self.y = y

    def area(self):
        return self.x * self.y
    
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        super().__init__(radius, radius)

    def area(self):
        return 3.14 * super().area()
    # self.radius * self.radius
           
rec = Shape(3,4)
print(rec.area())

c = Circle(5)
print(c.area)