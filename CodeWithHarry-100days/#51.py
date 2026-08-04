# Seek() and tell() function

with open('#49.txt' , 'w') as f:
    #move to the 10byte of the file
    f.seek(10)
    print(f.tell())
    
    #read the next 10 byte
    data = f.read(5)

#tell function returns the current position of, bytes