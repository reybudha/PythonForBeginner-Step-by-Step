# Function Caching in Python.
# if one calculation happen then it know another mean it save(memoize) data of
# calculation cache to run another time
from  functools import lru_cache
import time

@lru_cache(maxsize=None)
def fx(n):
    time.sleep(5)
    return n*5

print(fx(20))
print("doone for 20")
print(fx(2))
print("doone for 2")
print(fx(6))
print("doone for 6")

print(fx(20))
print("doone for 20")
print(fx(2))
print("doone for 2")
print(fx(6))
print("doone for 6")