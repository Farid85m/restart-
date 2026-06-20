# Lesson 1 
# Exercises

# Exercise 1
# name = input("Enter the name : ")
# command_name = input("Enter the command name : ")
# robot_name = input("Enter the robot name : ")
# race_category = input("Enter race category : ")

# "===RoboChallenge2026==="
# print(f"Participant : {name}")
# print(f"Command name : {command_name}")
# print(f"Robot name :{robot_name}")
# print(f"Race category :{race_category}")

# Exercise 2
# first_name = input("Enter the name : ")
# last_name = input("Enter the last name : ")
# age = int(input("Enter the age : "))
# city = input("Enter the city name : ")
# school = input("Enter the school name : ")

# print(f"First name : {first_name}")
# print(f"Last name : {last_name} ")
# print(f"Age : {age}")
# print(f"City :{city}")
# print(f"School : {school}")

# Exercise 3

# a = 7
# b = 6

# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)
# print(a // b)
# print(a % b)
# print(a ** b)

# Exercise 4

# name = input("Enter the your name : ")
# age = int(input("Enter the your age : "))

# print(f"Hello {name}")
# print(f"Your age  {age}")
# print(f"You will be {age + 1} next year")

# Exercise 5

# price = float(input("Enter the price : "))
# count = int(input("Enter the count  : "))
# total = 0

# print(f"Product price : {price}")
# print(f"Product count : {count}")
# print(f"{price * count}")

# Exercise 6
# name = "Python"
# age = 30
# price = 19.99
# is_easy = True
# count = "100"

# print(type(name))
# print(type(age))
# print(type(price))
# print(type(is_easy))
# print(type(count))

# Exercise 7

# name = "Ali"
# age = 20
# print(f"Ad : {name}")
# print(f"Gelen il yas : {age + 1}")

# Exercise 8

# lenght = int(input("Enter the length : "))
# width = int(input("Enter the width : "))
# area = lenght  * width

# print(f"Lenght : {lenght}")
# print(f"Width : {width}")
# print(f"Area : {area}")

# Exercise 9

# celsius = int(input("Enter the celsius : "))

# fahrenheit = celsius * 9 / 5 + 32

# print(f"Celsius : {celsius}")
# print(f"Fahreneit : {fahrenheit}")

# Exercise 10

# name = input("Enter the name  : ")
# age = int(input("Enter the age : "))
# favourite_subject = input("Enter the favourite lesson : ")
# weekly_class_time = int(input("Enter the weekly class time : "))


# print(f"My name is {name}")
# print(f"I am {age}")
# print(f"My favourite subject is {favourite_subject}")
# print("I study 8 hours a week.")
# print(f"I study about {weekly_class_time} hours a month ")


# -----------------------------------------------------------------------------------
# -----------------------------------------------------------------------------------
# -----------------------------------------------------------------------------------

# Exercise 1

# user_age  = int(input("Enter the user age : "))

# if user_age >=18:
#     print("Siz yetkin yasdasiniz")
# else:
#     print("Siz yetkin yasda deyilsiniz")


# Exercise 2

# number = int(input("Ente the number : "))

# if number % 2 == 0:
#     print("Eded cutdur")
# else:
#     print("Eded tekdir")

# Exercise 3

# number = int(input("Enter the number : "))

# if  number >0:
#     print("Eded musbetdir")
# elif number<0:
#     print("Eded menfidir")
# else:
#     print("Eded sifirdir")

# Exercise 4

# user_point = int(input("Enter the your exam point(0-100) : "))

# if user_point >=91:
#     print("Ela")
# elif user_point >=81:
#     print("Yaxsi")
# elif user_point >=71:
#     print("Normal")
# elif user_point >=61:
#     print("Kafi")
# elif user_point >=51:
#     print("Kesildi")

# Exercise 5

# correct_password = "python1234"

# password = input("Enter the password : ")

# if password == correct_password:
#     print("Giris ugurludur")
# else:
#     print("Parol yalnisdir")

# Exercise 6

# correct_username = "admin"
# correct_password = "1234"

# username = input("Enter the username : ")
# password = input("Enter the password  : ")

# if correct_password == password:
#     if correct_username == username:
#         print("Sisteme xos geldiniz")
# else:
#     print("Melumatlar sehvdir")

# Exercise 7

# product_price = int(input("Enter the product price : "))

# if product_price >=100:
#     endirim_faizi = 20
# else:
#     endirim_faizi = 5

# endirim_meblegi  = product_price * (endirim_faizi / 100)
# final_price = product_price - endirim_meblegi

# print(f"Esas qiymet : {product_price} ")
# print(f"Endirim faizi : {endirim_faizi}%")
# print(f"Endirim meblegi : {endirim_meblegi} ")
# print(f"Yekun qiymet : {final_price} ")

# Exercise 8 

# week_number = int(input("Enter the week number : "))

# if week_number == 1:
#     print("Bazar ertesi")
# elif week_number == 2:
#     print("Cersenbe axsami")
# elif week_number == 3:
#     print("Cersenbe")
# elif week_number == 4:
#     print("Cume axsami")
# elif week_number == 5:
#     print("Cume")
# elif week_number == 6:
#     print("Senbe")
# elif week_number ==  7:
#     print("Bazar")
# else:
#     print("Yalnis gun nomresi daxil edilidi")

# Exercise 9

number1 = int(input("Enter the number : "))
number2 = int(input("Enter the number : "))

if number1 == 0:
    if number2 == 0:
        print("Yalnis eded secildi")

print(f"{number1} + {number2} = {result}")
print(f"")
print(f"")
print(f"")