# # Finally keyword in Pyrhon:
#  finally keyword in Python defines a block of code that always executes, regardless of whether an exception occurs or is handled within the associated try and except blocks.  It is primarily used for cleanup operations, such as closing files, releasing resources, or disconnecting from databases, ensuring these tasks are completed even if the program terminates abruptly.The

# try:
#     Code that may raise an exception
#     risky_operation()
# except ExceptionType:
#     Handle specific exceptions
#     handle_error()
# finally:
#      Code that always executes
#      cleanup_resources()   

def func1():
    try:
        l = [1 , 2 , 6 , 7]
        i = int(input("Enter the index :"))
        print(l[i])
        return 1
    
    except:
        print("Some error occured")
        return 0
    
    finally:
        print("I am always executed")

x = func1()
print(x)