#AsyncIO in Python.
# asyncio is used as a foundation for multiple Python asynchronous frameworks that provide high-performance network and web-servers, database connection libraries, distributed task queues, etc.

import time
import asyncio
import requests


async def function1():
    print("func 1")
    URL = "https://wallpapers.com/wallpapers/4k-nature-landscape-tjosigpz96t5pkj6.html"
    response = requests.get(URL)
    open("instagram2.jpg", "wb").write(response.content)

    
async def function2():
    print("func 2")
    URL = "https://wallpapers.com/wallpapers/4k-nature-landscape-tjosigpz96t5pkj6.html"
    response = requests.get(URL)
    open("instagram2.jpg", "wb").write(response.content)

async def function3():
    print('func 3')
    URL = "https://wallpapers.com/wallpapers/4k-nature-landscape-tjosigpz96t5pkj6.html"
    response = requests.get(URL)
    open("instagram2.jpg", "wb").write(response.content)

async def main():
    # await function1()
    # await function2() # it takes time to downloads
    # await function3() # 3 file on by one
    #return 3#it stop code to under line
    L = await asyncio.gather(
        function1(),
        function2(),# it downloads 3 file at a time
        function3(),
    )
    print(L)
asyncio.run(main())

# to explore more search in docs.python



