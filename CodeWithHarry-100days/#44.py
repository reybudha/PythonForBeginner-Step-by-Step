# How import works in Python.
# Python's import system allows code in one module to access code in another by searching for, loading, and binding modules to the current namespace.  When an import statement executes, Python first checks the sys.modules cache; if the module is not found, it searches the directories listed in sys.path (derived from the environment, current directory, and installation paths) to locate the corresponding .py file or package.
# The process involves three main steps: searching for the module using built-in finders and loaders, executing the module’s code to create a new module object (which serves as the module's namespace), and binding the resulting module object to a name in the local scope.  Python ensures each module is loaded and executed only once, caching it in sys.modules to prevent redundant processing and ensure consistency.

#1

import math

math.floor(4.231)

# 2

import math

result = math.sqrt(9)
print(result)  # Output: 3.0

#3

from math import sqrt , pi
result = sqrt(9) * pi
print(result) # Output: 3.0

#4

# importing everything
# It's also possible to import all functions and variables from a module using the * wildcard. However, this is generally not recommended as it can lead to confusion and make it harder to understand where specific functions and variables are coming from.
# if we import math then we need to call like math.sqrt(16))
# if we use from math import * the we dont need to call sqrt(16))
# 
from math import *

result = sqrt(9)
print(result)  # Output: 3.0

print(pi)  # Output: 3.141592653589793

# 5
#mean we call the man sqrt with s
from math import pi , sqrt as s
import math as m

result = m.sqrt(9) * m.pi
print(result) #Output: 3.5


#6

# The dir function
# Finally, Python has a built-in function called dir that you can use to view the names of all the functions and variables defined in a module. This can be helpful for exploring and understanding the contents of a new module.

import math

print(dir(math))# it tell which functions math carry out
# This will output a list of all the names defined in the math module, including functions like sqrt and pi, as well as other variables and constants.
print(math.nan , type(math.nan))