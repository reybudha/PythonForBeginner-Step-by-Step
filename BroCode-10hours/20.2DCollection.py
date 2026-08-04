# fruit = ['apple','orange','banana','coconut']
# vegetable = ['celery','carrots','patatoes']
# meats = ['chiken','fish','turkey']

# groceries = [fruit, vegetable, meats]

# print(groceries[1][2])




groceries = [["apple","orange","banana","coconut"],
             ["celery","carrots","potatoes"],
             ["chiken","fish","turkey"]]

for collection in groceries:
    for food in collection:
        print(food, end="  ")
    print()


num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7 ,8 ,9),
           ("*", 0, "#"))

for row in num_pad:
    for num in row:
        print(num, end=" ")
    print()