# Decorators in Python.
# Python decorators are a powerful and versatile tool that allow u to modify the behaviour of functions and methods .

def greet(fx):
    def mfx(*args, **kwargs):
        print('Good morning')
        fx(*args, **kwargs)
        print("Thnaks for using this function")
    return mfx
# it is like decotarating house form flower mean whem we use @geet it say what we pu in that decorat efuntion when we dont them it doest call

@greet
def hello():
    print("hello world! ")
hello()

@greet
def add(a,b):
    print(a+b)

add(2,4)