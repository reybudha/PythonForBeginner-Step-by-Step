# Python writing files (.txt, .json, .csv)


                    #FOR .txt

txt_data = " I like pizza!"

file_path = "output.txt"

# read mean create file and save input.
try:

    with open(file_path, "w") as file:
        file.write(txt_data)
        print(f"txt file {file_path} was created")
except FileExistsError:
    print("That file already exist")

# append mean modidy already exist file.
try:

    with open(file_path, "a") as file:
        file.write( "\n"+ txt_data)
        print(f"txt file {file_path} was created")
except FileExistsError:
    print("That file already exist")


# Another Example
txt_data = " I like pizza! ok"

file_path = "output.txt"


employees = ["Eugene", "Squidward","Spongebob","Patrick"]


try:

    with open(file_path, "w") as file:
        for employee in employees:
            file.write(employee + "/n")
        print(f"txt file {file_path} was created")
except FileExistsError:
    print("That file already exist")




#                   For .json

import json

employee = {
    "name" : "Spongebob",
    "age"  : 30,
    "job"  : "cook"
 }


file_path = "output1.txt"


try:

    with open(file_path, "w") as file:
        json.dump(employee, file, indent=4)
        print(f"json file {file_path} was created")
except FileExistsError:
    print("That file already exist")


#                   For .csv

import csv

employees = [["Name", "Age", "job"],
             ["Spongebob", 30, "Cook"],
             ['Patrick', 39, "Unployed"],
             ["sandy", 27, "Scientist"]]

file_path = "output2.txt"

try:

    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file {file_path} was created")
except FileExistsError:
    print("That file already exist")
