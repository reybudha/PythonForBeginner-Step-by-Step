#FileIO
#For modify file like to read, write , append.
#read mean to know what exectaly in there file.
#write mean we want to write something inside file.
#append mean to modify already made file .
f= open("FileIO2.txt" ,"w")
f.write("My name is rey")
f.close

#OR

with open("FileIO2" , "w") as f:
    f.write("my name is rey")
#in this condition we dont have to use f.close

# eg:
f = open('open.txt', 'r')
f.write('my name is reuy')
f.close
