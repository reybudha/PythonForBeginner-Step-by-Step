# Dictionaries in Python.


dic = {
    344: "harry",
    56: "shubham",
    678: "Zalir",
    567: "ok",
}
print(dic[56])

info = {'name':'Karan', 'age':19, 'eligible':True}
print(info)
print(info.keys())
print(info['name']) # if there isnt name there it show error but
print(info.get('name')) # if there isnt any them it only show None

for key in info.keys():
    print(f"The value corresponding to the key {key} is {info[key]}")

for key, vaule in info.items():
    print(f"The value corresponding to the key {key} is {vaule}")


