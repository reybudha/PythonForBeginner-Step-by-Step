# if _name_ == __main__: (this script can be imported OR run standalone)
#                         Functions and classes in this module can be reused
#                         without the main block of code executing

def duck(ok):
    #Your program goes here
    print(f"ur favourite drink is {ok}")

duck("nice")

if __name__ == '__main__':
    print(duck)
