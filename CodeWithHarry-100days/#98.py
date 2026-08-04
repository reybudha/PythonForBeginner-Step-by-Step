# Multiprocessing in Python.

import multiprocessing
import concurrent
import requests 
from concurrent.futures import ProcessPoolExecutor
def doownloadFile(url, name):
    print(f"Started Downloaing {name}")
    response = requests.get(url)
    open(f"{name}.jpg", "wb").write(response.content)
    print(f"finish downloading {name}")

if __name__=="__main__":
    url = "https://picsum.photos/200/300"
    # pros = []
    # for i in range(5):
    # #downloadFile(url, i)
    #     p = multiprocessing.Process(target=doownloadFile, args=[url, i])
    #     p.start()
    #     pros.append(p)

    # for p in pros:
    #     p.join()

with concurrent.futures.ProcessPoolExecutor() as executor:
    l1 = [i for i in range(60)]
    l2 = [i for i in range(60)]
    results = executor.map(doownloadFile, l1, l2)
    for r in results:
        print(r)

# for deep in python see docss python