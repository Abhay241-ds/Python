x=7
if x>10:
    print("x is greater than 10")
elif x>5:
    print("x is greater than 5 but less than 10")
elif x == 5:
    print("x is equal to 5")
else:
    print("x is less than 5")

#____________________________________________________________________

#    categorizing data
# age=8
# if age<18:
#     category = "Minor"
# elif age<65:
#     category = "Adult"
# else:
#     category = "senior citizen"
# print("category",category)


#______________________________________________________________________________

#   Match case statement:-
# ->The match case stmt, introduce in python 3.10, provides pattern matchng similar
# to switch stmt in other language.
#   Syntax:-
# def http_status(code):
#     match code:
#         case 200:
#             return "OK"
#         case 400:
#             return "Bad Request"
#         case 404:
#             return "Not Found"
#         case 500:
#             return "Internal Server Error"
#         case _:#By default
#             return "Unknown Status"
# print(http_status(200))# o/p : OK
# print(http_status(404))# o/p : Not Found
# print(http_status(800))

#___________________________________________________________________________

#       Tuples and Tuples method
#->A tuple in python is an ordered, immutable collection of elements. It is similarto a list, but once
#created, its elements cannot be modified.
# Emptyy tuple
empty_tuple = ()
# tuple with elements
numbers=(1,2,4)
#  mixed datatype tuple
t1 = (1,"Hello",3.14,True)
#  single element tuple
t2 = (42,)#',' is 


# Accessing tuple element
t = (10,20,30)
print(t[1:3])

#________________________________________________________________________________________________

# Tuple packing and unpacking



            

