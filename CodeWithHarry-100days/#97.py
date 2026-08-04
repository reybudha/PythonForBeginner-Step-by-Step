# Multithreadig in Python.
# Multithreading is a technique in programming that allows multiple threads of execution to run concurrently within a single process. In Python, we can use the threading module to implement multithreading. 
# In this tutorial, we will take a closer look at the threading module and its various functions and how they can be used in Python

import threading as t
import time as ti
from concurrent.futures import ThreadPoolExecutor

# Indicates some task being done 
def func(seconds):
    print(f'Sleppping for {seconds } secondas')
    ti.sleep(seconds)
    return seconds

def main():
    time1 = t.perf_counter()
    # Normal Code
    # func(7)
    # func(4)
    # func(1)

    # Same Code using Thread.
    t1 = t.Thread(target=func , args=[4])
    t2 = t.Thread(target=func , args=[2])
    t3 = t.Thread(target=func , args=[1])
    t1.start()
    t2.start()
    t3.start()
    # upper code for done task in one time.

    t1.join()
    t2.join()
    t3.join()

    #Calculating time
    t2 = t.perf_counter()
    print(t2 - t1)

def poolingDemo():
    with ThreadPoolExecutor() as executor:
        # future1 = executor.submit(func, 3)
        # future2 = executor.submit(func, 2)
        # future3 = executor.submit(func, 4)
        # print(future1.result())
        # print(future2.result())
        # print(future3.result())

        l = [1, 2, 3, 5]
        results = executor.map(func, l)
        print(results)

poolingDemo()