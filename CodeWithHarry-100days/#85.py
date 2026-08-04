# # Creating commmand line utility:
# # A command-line utility in Python is a text-based program that users interact with via a terminal or command prompt, accepting commands and arguments to perform specific tasks such as automation, file management, or data processing.  Unlike graphical user interfaces (GUIs), these tools are lightweight, efficient, and easily scriptable, making them ideal for system administration and developer workflows

# import argparse
# import requests 
# def download_file(url, local_filename):
#     local_filename = url.split('/')[-1]
#     # NOTE the stream=True parameter below
#     # with requests.get(url, stream=True) as r:
#         r.raise_for_status()
#         with open(local_filename, 'wb') as f:
#             for chunk in r.iter_content(chunk_size=8192): 
#                 # If you have chunk encoded response uncomment if
#                 # and set chunk_size parameter to None.
#                 #if chunk: 
#                 f.write(chunk)
#     return local_filename

# parser = argparse.ArgumentParser()

# # Add command line arguments 

# parser.add_argument("url",help="Url of the file  to download")
# parser.add_argument("output", help="by which do u want to save ur file ")

# # Parse the arguments.
# args = parser.add_args()

# # Use the arguments in ur code
# print(args.url)
# print(args.output)
# download_file(args.url, args.output)

