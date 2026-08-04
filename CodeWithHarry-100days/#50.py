# Read,Readlines and other methods
# To read file line by line we use.

f = ( '#49.txt' , 'r')
while True:
    line = f.readline()
    if not line:
        break
    print(line)