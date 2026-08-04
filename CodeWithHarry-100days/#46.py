# Os module in Python. It is an build-in module
# The os module is a built-in Python library that provides a portable interface for interacting with the underlying operating system, allowing code to run consistently across Windows, macOS, and Linux.  It is part of the standard library, meaning it requires no separate installation and is accessed via import os

# Firstly check os module in google to know dif features

import os

if(os.path.exists("data")):
    os.mkdir("data")

os.mkdir("bishal.py") #It is an command to make folder.

for i in range(0, 100):
    os.mkdir(f"data/day (i+1)") # To make folder from day 1 to 100

for i in range(0, 100):
    os.mkdir(f"data/Tutorial{i+1}", f"data/Tutorial  {i+1}") # To raname of  folder from day 1 to 100

import os
folders = os.listdir("data")

print(folders)

for folder in folders:
    print(folder)
    print(os.listdir(f"data/{folder}")) #To know the data of folder.

print(os.getcwd())
os.chdir("/Users")
print(os.getcwd()) # To change the dir in terminal


# Example 
import os

if (not
    os.path.exists("data")):
    os.mkdir("data ")

for i in range( 0 , 100):
    os.mkdir(f"data/Day{i+1}")