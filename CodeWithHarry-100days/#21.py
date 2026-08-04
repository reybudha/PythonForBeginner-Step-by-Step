#Functions Arguments in Python.
# There are 4 types of arguments that we can provide to the function.
# 1. Defult arguments.
# 2. Keyword aguments.
# 3. Variable length arguments.
# 4. Required arguments.


#1. Defult Arguments 
# We can provde defult value creating a function.

def name(fname , mname="Jhon", lname="wattson"):
    print("Hello ," , fname ,mname, lname)

name("Any")

#2. Keyword Arguments
# We can provide arguments with key=value, this way the interpreter recognizes the arguments by the parameter by the parameter name.

def name(gname , nname , mname):
    print("Hello, " , gname , nname, mname)

name("Rey , " , "Handsome", "Boy")

#3. Variable length arguments.

def name(ok):
    print("Hello, " , name [0], name[1],name[2])

name('James' , 'beckham', 'barmes')

#4. Required Arguments.

