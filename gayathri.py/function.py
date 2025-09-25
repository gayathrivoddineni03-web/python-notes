# f=open("data.txt","w")
# f.write("hello,python!\n")
# f.close()

# f=open("data.txt","r")
# print(f.read(5))
# print("pointer at:",f.tell())
# f.seek(0)
# print(f.read(5))
# f.close()

# def square(x):
#     return x*x
# numbers = [1,2,3,4,5]
# squared = list(map(square,numbers))
# print(squared)

# def is_even(x):
#     return x%2 == 0
# numbers = [1,2,3,4,5,6]
# even_numbers =list(filter(is_even,numbers))
# print(even_numbers

# from functools import reduce
# def add(x,y):
#     return x+y
# numbers =[1,2,3,4,5]
# sum_numbers= reduce(add,numbers)
# print(sum_numbers)


# try:
#     x=10/0
# except zero division error :
#    print(" x cannot divide by zero")
# finally:
#    print(" program ended")

# try:
#     num = int("abc")
#     result = 10/0
# except value error:
#     print(" x invalid number")
# except zero division error:
#     print("x cannot divide by zero")
# finally:
#     print(" done")



# try:
#    f=open("data.txt")
# except Exception as e:
#    print("Error:",e)
# finally:
#    print("File handling attempted")