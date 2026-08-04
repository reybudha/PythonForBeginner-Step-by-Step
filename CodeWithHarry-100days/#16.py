# Match Case Statement:

#  match subject:
#     case pattern1:
#           Code block if pattern1 matches
#     case pattern2:
#           Code block if pattern2 matches
#     case _:
#          Code block if no pattern matches

x = int(input("Enter the value of x :  "))

match x:
    # if x is 0
    case 0:
        print("x is zero")
    #case with if-condtion
    case 4:
        print("Case is 4")

    case _ if x!=90:
        print(x, "is not 90")

    case _ if x!=80:
        print(x, "is not 80")

    case _ :
        print(x)