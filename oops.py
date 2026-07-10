# class student: #class name
#     name = "rahul" #attribute
#     def study(self): #represents current object
#         print("rahul is studying")
# s1 = student() #s1 is a object
# print(s1.name)
# s1.study() #study is a method

# class student: 
#     def details(self):
#         print("had breakfast")
# s1 = student()
# s1.details()

# student.details(s1)

# class student:
#     def __init__(self,name,age): #constructor
#         self.name = name
#         self.age = age
# s1 = student("rahul",20)
# s2 = student("yuvraj",21)
# s3 = student("sachin",22)
# print(s1.name,s1.age)
# print(s2.name,s2.age)
# print(s3.name,s3.age)

# class bank:
#     def __init__(self,balance):
#         self.balance = balance

#     def check_balance(self):
#         print(self.balance)

# account = bank(5000)
# account.check_balance()

# class user:
#     def __init__(self,name):
#         self.name = name
#     def login(self):
#         print(self.name,"is logged in")

# u1=user("nibbi")
# u1.login()
# u2=user("yuvraj")
# u2.login()

######################################################
# class father:
#     def house(self):
#         print("father has a house")
# class son(father):
#     def car(self):
#         print("son has a car")
# s=son()
# s.house()
# s.car()
###################################################

# class grandfather:
#     def land(self):
#         print("grandfather has a land")
# class father(grandfather):
#     def house(self):
#         print("father has a house")
# class son(father):
#     def bike(self):
#         print("son has a bike")
# s=son()
# s.land()
# s.house()
# s.bike()
###############################################

# class father:
#     def house(self):
#         print("father has a house")
# class mother:
#     def car(self):
#         print("mother has a car")
# class son(father,mother):
#     def bike(self):
#         print("son has a bike")
# s=son()
# s.house()
# s.car()
# s.bike()
####################################################
# class father:
#     def house(self):
#         print("Father has 2 house") 
# class son(father):
#     def house(self):
#         print("son has 1 house")
# class daughter(father):
#     def house(self):
#         print("daughter has 1 house")
# s=son()
# s.house()
# s=daughter()
# s.house()
########################################################
# class student:
#     def __init__(self,name):
#         self.name = name

#     def __str__(self):
#         return self.name
    
# s = student("king")
# print(s)

# def login(func):
#     def wrapper():
#         print("checking login")
#         func()
#     return wrapper
# @login
# def dashboard():
#     print("dashboard page")
# dashboard()

# def message(func):
#     def wrapper():
#         print("function started")
#         func()
#         print("function ended")
#     return wrapper
# @message
# def hello():
#     print("hello python")
# hello()

# @message
# def bye():
#     print("bye python")
# bye()

# import json

# from sympy import python
  
# student = {
#     "name": "John",
#     "age": 30
# }
# data = json.dumps(student)
# print(data)
# #######################################
# import json
# json_string = '{"name": "John", "age": 30}'
# student_dict = json.loads(json_string)
# print(student_dict)
# print(student_dict["name"])
import requests

response = requests.get("https://api.github.com/users/python")
data= response.json()
print(data)



