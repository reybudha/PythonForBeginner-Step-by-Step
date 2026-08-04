import random as r

# print(help(r))
# number = r.randint(1, 6)

# low = 1
# high = 100

options = ("rock","paper","scissors")
opiton = r.choice(options)

cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
print(r.shuffle(cards))
print(cards)