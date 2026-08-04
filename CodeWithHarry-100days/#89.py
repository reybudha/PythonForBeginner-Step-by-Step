# # Rquests module in python
# # Requests module in python
# # The Python Requests module is an HTTP library that enables developers to send HTTP requests in Python. This module enables you to send HTTP requests using Python code and makes it possible to interact with APIs and web services.
# import requests

# response = requests.get("https://google.com")
# print(response.text)


# url = "https://google.com"

# dat = {
#     "title": 'foo',
#     "body": 'bar',
#     "userId": 1,
# }
# headers = {
#     'Contemt-type': 'application/json; charset=UTF-8'
# }
# response = requests.post(url, headers=headers, json=data)
# print(response.txt)

# # search  for requests for more info


# # by using  bs4(beautyfulsoup ) module 

# from bs4 import BeautifulSoup

# url = "https://google.com"

# u = requests.get(url)
# print(u.text)

# #2

# soup = BeautifulSoup(r.txt, 'html.parser')
# for heading in soup.find_all("h2"):
#     print(heading.text)