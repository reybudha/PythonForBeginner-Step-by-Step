# for loops = execute a block of code a fixed number of times.
#             You can iterate over a range, string, sequence, etc.


for i in reversed(range(1, 10, 2)):
    print(i)

print('Happy new year! ')


credit_card = "1234-5678-9012-3456"

for x in credit_card:
    print(x)


for x in range(1, 21):
    if x==13:
        break # It skips the no 13
    else:
        print("ok")