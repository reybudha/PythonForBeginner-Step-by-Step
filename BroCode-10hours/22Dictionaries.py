# disctionary = a collection pf {key:value} pairs
#               ordered and changeable. No duplicates

capitals = {"USA": "Washington DC",
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}

print(dir(capitals))
print(help(capitals))
print(capitals.get('Japan')) #Ans :None 

if capitals.get("Russia"):
    print("thts capitl exit")
else:
    print("that doest exit")


capitals.update({"Germany":"Berlin"})
capitals.update({"USA":"Detroit"})
capitals.pop("China")
capitals.popitem()
capitals.clear()

keys = capitals.keys()

for key in capitals.keys():
    print(keys)


values = capitals.values()
for value in capitals.values():
    print(value)

items = capitals.items()
for key, value in capitals.items():
    print(f"{key}: {value}")