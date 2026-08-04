# Python reading files (.txt , .json , .csv)


#                    For .txt

file_path = "output.txt"


try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("That file was not found")

except PermissionError:
    print("You dont have permission to read that file")


#                     For .json


import json

file_path = "output1.txt"


try:
    with open(file_path, "r") as file:
        content = json.load(file)
        print(content)

except FileNotFoundError:
    print("That file was not found")

except PermissionError:
    print("You dont have permission to read that file")


#                     For .csv


import csv

file_path = "output2.txt"


try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
            print(line[0])
            print(line[1])
            print(line[3])

except FileNotFoundError:
    print("That file was not found")

except PermissionError:
    print("You dont have permission to read that file")