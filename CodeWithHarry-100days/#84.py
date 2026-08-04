# Time Moudle in Python.

import time

def usingWhile():
    i=0
    while i<100:
        i = i + 1
        print(i)

def usingFor():
    for i in range(100):
        print(i)

init = time.time()
usingFor()
t1 = time.time() - init
init = time.time()
usingWhile()
print(time.time() - init)
print(t1)

# time.sleep()

#after print 4 then it tool 3 seconds to print another line.
print(4)
time.sleep(3)
print("This is printed after 3 second")


# time.strftime()
# it tells our local time
t = time.localtime()
formatted_time = time.strftime("%Y-%m-%d %H:%M%S", t)

print(formatted_time)

