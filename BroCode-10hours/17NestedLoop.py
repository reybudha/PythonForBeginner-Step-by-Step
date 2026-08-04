# nested loop = A loop within another loop (outer, inner)
#               outer loop:
#                   inner loop:


rows  = int(input("Enter the # of rows:  "))
columns  = int(input("Enter the # of columns:  "))
symbol  = input("Enter a symbol to use:  ")


# for i in range(3):
#     for y in range(1, 10):
#         print(y, end='') #  end mean print in same line
#     print() #  print the code each 1-9 in 3 horizantal lines


for i in range(rows):
    for y in range(columns):
        print(symbol, end='') #  end mean print in same line
    print() #  print the code each 1-9 in 3 horizantal lines

