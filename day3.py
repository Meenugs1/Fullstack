from logging import root
from os import write


# student=("ram","sam","rana")
# print(student[-3])
# ####tuple is a collection which is used to store multiple items in a single variable
# numbers=(10,20,30,40)
# print(numbers[-3])

# data=(1,2,3)
# data[0]=100
# print(data)

# x=(1,2,3,2,1,1,1)
# print(x.count(1))
# print(x.count(2))
# print(x.count(3))

# x=("apple","banana","grapes","banana")
# print(x.index("apple"))
# print(x.index("banana"))
# print(x.count("banana"))

# num=(10,20,30,40,50)
# print(num[1:4])
# print(num[0:3])

####################sets###################
# set is a collection which is used to store multiple items in a single variable 

# x={1,2,3,2,1,1,1}
# print(x)
# data={1,2,3}
# data.add(4)
# print(data)
# data.remove(2)
# print(data)

# a={1,2,3}
# b={3,4,5}
# print(a|(b))
# print(a&(b))

# def greeting():
#     print("hello students")
# greeting()

# def add():
#     return 10+20
# result=add()
# print(result)

# def sub():
#     return 20-10
# result=sub()
# print(result)

# def mul():
#     return 10*20
# result=mul()
# print(result)

# def div():
#     return 20/10
# result=div()
# print(result)

# def add(a,b):
#     print(a+b)
# add(10,20)

# def sub(a,b):
#     print(a-b)
# sub(20,10)

# def mul(a,b):
#     print(a*b)
# mul(10,20)

# def div(a,b):
#     print(a/b)
# div(20,10)

# def meenu(*numbers):
#     print(numbers)
# meenu(10,20,30,40,50,60)

# def add(*num):
#     total=0
#     for i in num:
#         total+=i
#     print(total)
# add(10,20,30,40,50,60)

# def student(**details):
#     print(details)

#     student(
#         name="ram",
#         age=20,
#         job="sales"
#     )
# def student(**details):
#     print("name",details["name"])
#     print("age",details["age"])
#     print("job",details["job"])
# student(
#     name="ram",
#     age=20,
#     job="sales"
# )

# def square_root(x):
#     return x ** 0.5
# print(square_root(16))

# def square(x):
#     return x *x
# print(square(16))
# square = lambda x: x * x
# print(square(25))

# add = lambda a,b: a+b
# print(add(10,20))

# even_odd = lambda x:"Even" if x%2==0 else "Odd"
# print(even_odd(10))
# print(even_odd(11))

# meenu = lambda x:"Even" if x%2==0 else "Odd"
# print(meenu(10))
# print(meenu(7))

# upper = lambda x:x.upper()
# print(upper("hello students"))

# lower = lambda x:x.lower()
# print(lower("HELLO STUDENTS"))

# text = lambda name:name.upper() 
# print(text("meenu"))

# file = open("student.txt","w")
# file.write("Hello, students!")
# file.close()

# print("Data written to the file successfully.")

# file=open("student.txt","r")
# data=file.read()
# print(data)
# file.close()

# file = open("student.txt","a")
# file.write("Welcome to the world of programming!")
# file.close()

# print("Data appended to the file successfully.")

# file=open("student.txt","r")
# print(file.read())
# file.close()

# try:
#     a=10
#     b=0
#     print(a/b)
# except:
#     print("something went wrong")

# try:
#     num=int(input("Enter a number:"))
#     print(num)
# except ValueError:
#     print("only numbers are allowed")

# try:
#     a=int(input("enter A:"))
#     b=int(input("enter B:"))
#     print(a/b)
# except ZeroDivisionError:
#     print("cannot divide by zero")
# except ValueError:
#     print("enter only numbers")

# try:
#     file=open("data.txt")
#     print(file.read())
# except:
#     print("file error")

# finally:
#     print("program completed")

try:
    print(10/2)
except:
    print("error")
else:
    print("success")
