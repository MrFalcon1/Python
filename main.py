                                                                    # Lesson-1
# o'zgaruvchilar

# ism = "Jahongir"
# yosh = 15
# boy = 1.71

# print(f"Mening ismim {ism}, yoshim {yosh} va bo'yim {boy} ")
# # ********************************************************************************************###################################
# # Lesson-2
# # Operatorlar

# a = 5
# b = 2
# print(a // b)
# print(a % b)
# print(a ** b)

# # taqqoslash

# print(a==b) #False. 
# print(a != b)#True.
# print(a > b)#True.
# print(a < b) #False.
# print(a >= b)#True.
# print(a <= b) #False.

# qiymat olish

# ism = input ('ismingizni kiriting: ')
# yosh = int(input('yoshingizni kiriting: '))

# print(f"salom {ism}! yoshingiz {yosh}")


# shartli operator

# baho = int(input("Baho kiriting: "))

# if baho>= 90:
#     print("A'lo")
# elif baho >=70:
#     print("Yaxshi")
# elif baho>= 50:
#     print("Qoniqarsiz")
# else:
#     print("yomon")


# num = int(input("Son kiriting: "))

# if num % 2==0:
#     print("bu juft son")
# else:
#     print("bu toq son")


# for i in range(10,101, 5):
#     print(i)




#                     # Homework 1
# age = int(input("yoshingizni kiriting: "))

# if age<=6:
#     print("Bola")
# elif age<=17:
#     print("O'quvchi")
# elif age<=59:
#     print("Katta")
# else:
#     print("Pensioner")



#                     #Homework 2
# num1 = int(input("1-sonni kiriting: "))
# num2 = int(input("2-sonni kiriting: "))

# if num1 < num2:
#     print(f"{num2} {num1}dan katta")
# elif num1 > num2:
#     print(f"{num1} {num2}dan katta")
# else:
#     print(f"ikkalasi teng")


#######################################################################################################################################
                                                        # Lesson-3: Mavzu: for sikili/loop

# for i in range(5):
#     print(i)

# #####################

# mevalar = ["olma", "anor", "qulupnay", "banan"]

# for meva in mevalar:
#     print(meva)

######################

# brand = ["Samsung", "Iphone", "Xiome", "Honor", "Nokia"]

# for i in brand:
#     print(i)

# num1 = int(input("1-sonni kiriting: "))
# num2 = int(input("2-sonni kiriting: "))
# amal = input("Amalni kiriting (+, -, *, /) ")

# if amal == "+":
#     print(f"{num1} + {num2} = {num1+num2}")
# elif amal == "-":
#     print(f"{num1} - {num2} = {num1-num2}")
# elif amal == "*":
#     print(f"{num1} * {num2} = {num1*num2}")
# elif amal == "/":
#     print(f"{num1} / {num2} = {num1/num2}")

#####################

# num = 1

# while num <=5:
#     print(num)
#     num = num + 1

###################

# passw = "1234"
# parol = input("Parolni kiriting: ")
# while parol != passw:
#     if passw == parol:
#         print("hush kelibsiz")
#     else:
#         print("parol xato, qayta urining")
#         parol = input("Parolni kiriting: ")

####################################################
                                                    # HomeWork
# passw = "1234"
# attempt = 0

# while attempt < 5:
#     parol = input("Parolni kiriting: ")

#     if parol == passw:
#         print("Hush kelibsiz!")
#         break
#     else:
#         print("parol xato, qayta urining")   
#         attempt += 1

#     if attempt == 3:
#         print("3 marta noto'g'ri parol kiritdingiz.5 daqiqadan keyin qayta urinib ko'ring.")

#     elif attempt == 5:
#         print("5 marta noto'g'ri parol kiritdingiz. 1 soatdan keyin qayta urinib ko'ring.")
########################################################################################################################
                                                                # Lesson-4   Mavzu: LIst

# cars = ["Cobalt", "Gentra", "Damas", "Matiz"]

# cars.append("Kia")
# cars.insert(3, "Malibu")
# cars.remove("Matiz")
# cars.pop(0)
# print(len(cars))
# print(cars)

# shopping = []
# products = input("mahsulot kiriting: ")
# shopping.append(products)
# shopping.insert(1, input("yabgi mahsulot kiritng: "))
# shopping.pop(1)
# print(shopping)
# print(len(shopping))


# todolist = []
# while True:
#     print("1. Vazifa qo'shish")
#     print("2. Vazifani ma'lum joyga qo'shish")
#     print("3. oxirgi Vazifani o'chirish")
#     print("4. Vazifalarni ko'rish")
#     print("5. Chiqish")
#     tanlov = input("amalni tanlang: ")

#     if tanlov == "1":
#         name = input("Vazifa nomini kiriting: ")
#         todolist.append(name)
#         print(f"{name} vazifasi qo'shildi")
#     elif tanlov == "2":
#         name = input("Vazifa nomini kiriting: ")
#         index = int(input("Qaysi joyga qo'shmoqchisiz: "))
#         todolist.insert(index, name)
#         print(f"{name} vazifasi {index}-o'ringa qo'shildi")
#     elif tanlov == "3":
#         remove = todolist.pop()
#         print(f"{remove} vazifasi o'chirildi")
#     elif tanlov == "4":
#         print(todolist)
#     elif tanlov  == "5":
#         print("Dastur tugadi")
#         break
###############################################################################################################
                                    # HomeWork

# ytplaylist = []
# while True:
#     print("1. video qo'shish")
#     print("2. video ma'lum joyga qo'shish")
#     print("3. oxirgi video o'chirish")
#     print("4. video ko'rish")
#     print("5. Chiqish")
#     tanlov = input("amalni tanlang: ")

#     if tanlov == "1":
#         name = input("video nomini kiriting: ")
#         ytplaylist.append(name)
#         print(f"{name} video qo'shildi")
#     elif tanlov == "2":
#         name = input("video nomini kiriting: ")
#         index = int(input("Qaysi joyga qo'shmoqchisiz: "))
#         ytplaylist.insert(index, name)
#         print(f"{name} video {index}-o'ringa qo'shildi")
#     elif tanlov == "3":
#         remove = ytplaylist.pop()
#         print(f"{remove} video   o'chirildi")
#     elif tanlov == "4":
#         print(ytplaylist)
#     elif tanlov  == "5":
#         print("Dastur tugadi")
#         break

################################################################################################################################################
                                                # Lesson-5 Mavzu: Tuple
# t = (10, 20, 30)
# t[0]

# cars = ("Cobalt", "Gentra", "Damas", "Matiz")
# print(cars[2])

# odam = {"name": "Ali",
#         "age"  : 20}

# # o'qish
# odam["name"]

# # Qo'shish
# odam["kasb"] = "Dasturchi"

# # Kalitlar
# odam.keys()


# print(odam["kasb"])
################################################################################################################################################
                                                # HomeWork-1
# login = "admin"
# parol = 1234

# while True:
#     user_login = input("Loginni kiriting: ")
#     user_parol = int(input("Parolni kiriting: "))

#     if user_login == login and user_parol == parol:
#         print("Hush kelibsiz!")
#         break
#     else:
#         print("Login yoki parol xato, qayta urining.")

                                        # HomeWork-2
# age = int(input("Yoshingizni kiriting: "))

# if age >= 13:
#     print("Siz kinoni tomosha qila olasiz!")
# else:
#     print("Siz uchun ruxsat yo'q!")
                                        # HomeWork-3
# cost = int(input("Xarid summasini kiriting: "))

# if cost >= 500000:
#     print("siz uchun 10% chegirma bor:", cost - cost*0.1, "so'm")
# else:
#     print(cost)
                                        # HomeWork-4
# battary = int(input("Telefon batareyasi foizini kiriting: "))

# if battary < 20:
#     print("Telefonni zaryadlang")
# elif battary > 20 or battary < 80:
#     print("Batareya holati yaxshi")
# elif battary > 80:
#     print("Batareya deyarli to'la")
                                        # HOmeWork-5
# names = []
# for i in range(5):
#     name = input(f"{i+1}-ismni kiriting: ")
#     names.append(name)

# for i in range(5):
#     print(f"{i+1}. {names[i]}")
                                        # HomeWork-6
# parol = input("parolni kiriting: ")

# if len(parol) <8:
#     print("parol juda qisqa.")
# else:
#     print("parol qabul qilindi")
                                        # HomeWork-7
# son = int(input("Nechta mahsulot sotib olasiz? "))

# products = []

# for i in range(son):
#     product = input(f"{i + 1}-mahsulot nomini kiriting: ")
#     products.append(product)

# print()
# print("Siz sotib olgan mahsulotlar:")

# for product in products:
#     print(product)
                                        #HomeWork-9
# ismlar = []

# for i in range(5):
#     ism = input(f"{i + 1}-ismni kiriting: ")
#     ismlar.append(ism)

# qidiruv = input("ismni kiriting: ")

# if qidiruv in ismlar:
#     print("Topildi")
# else:
#     print("Topilmadi")
#                                         #HomeWork-10
# n = int(input("Mehmonlar sonini kiriting: "))

# mehmonlar = []
# for i in range(n):
#     ism = input(f"{i+1}-mehmon ismini kiriting: ")
#     mehmonlar.append(ism)

# print(f"Jami mehmonlar soni: {len(mehmonlar)}")
# if mehmonlar:
#     print(f"Birinchi mehmon: {mehmonlar[0]}")
#     print(f"Oxirgi mehmon: {mehmonlar[-1]}")
######################################################################################################


# kvadrat = lambda x: x ** 2

# print(kvadrat(5))

# ####

# a = 15
# b = 23

# big = lambda a, b: max(a, b)

# print(big(a, b))

# ###

# num = [2, 4, 6, 8, 10]

# result = list(map(lambda x: x * 3, num))

# print(result)

# ###

# names = ["ali", "vali", "sardor", "bobur"]

# result = list(map(lambda x: x.upper(), names))

# print(result)

# ###

# products = [
#     ("Laptop", 800),
#     ("Phone", 500),
#     ("Mouse", 25),
#     ("Keyboard", 70),
#     ("Monitor", 300)
# ]

# osish = sorted(products, key=lambda x: x[1])

# print(osish)

################################################################################################3

# import datetime

# hozir = datetime.datetime.now()
# print(hozir.now())
# next = hozir + datetime.timedelta(days=30)

# birthday = datetime.datetime(2011, 8, 25)
# print(birthday.strftime("%d-%m-%Y"))

# import math
# print(math.sqrt(144))
########################################################
# import math

# r = 8.9

# S = math.pi * math.pow(r, 2)
# print("Aylana yuzasi: ", {round(S, 2)})



# import numpy as np

# arr = np.array([1, 2, 3, 4, 5])

# print(arr)

# arr = [1,2,3,4,5,6,7,8,9]

# print(arr[1:5])
# print(arr[1:])
# print(arr[:5])
# print(arr[-1])
# print(arr[+1])


# arr2 = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]

# ]

# print(arr2[2][2])





# fruits = ['banan', 'olma', 'nok']


# index = 0

# for fruit in fruits:
#     print(index, fruit)
#     index +=1


# for index, fruit in enumerate(fruits):
#     print(index, fruit)
    
# students = ["Ali", "Vali", "Sardor"]

# for number, student in enumerate(students, start=1):
#     print(f"{number}. {student}")
    

#################################################################################
# from datetime import datetime


# class ParkingLot:
#     def __init__(self):
#         self.cars = {}

#     def park_car(self, plate_number):
#         self.cars[plate_number] = datetime.now()
#         print("Mashina parkovkaga kirdi!")

#     def unpark_car(self, plate_number):
#         if plate_number in self.cars:
#             start_time = self.cars[plate_number]
#             end_time = datetime.now()

#             time_difference = end_time - start_time
#             hours = time_difference.seconds / 3600

#             payment = hours * 5000

#             print("Mashina raqami:", plate_number)
#             print("Turgan vaqti:", hours, "soat")
#             print("Jami to'lov:", payment, "so'm")

#             del self.cars[plate_number]
#         else:
#             print("Bunday mashina topilmadi!")


# parking = ParkingLot()

# while True:
#     print("\n1 - Mashina kiritish")
#     print("2 - Mashina chiqarish")
#     print("3 - Chiqish")

#     choice = input("Tanlang: ")

#     if choice == "1":
#         plate = input("Mashina raqamini kiriting: ")
#         parking.park_car(plate)

#     elif choice == "2":
#         plate = input("Mashina raqamini kiriting: ")
#         parking.unpark_car(plate)

#     elif choice == "3":
#         print("Dastur tugadi!")
#         break

#     else:
#         print("Noto'g'ri tanlov!")
###################################################################################
class Book:
    def __init__(self, name):
        self.name = name
        self.status = "Mavjud"


class Library:
    def __init__(self):
        self.books = [
            Book("Python"),
            Book("JavaScript"),
            Book("HTML"),
            Book("CSS"),
            Book("C++")
        ]

        self.student_books = []

    def show_books(self):
        print("\nMavjud kitoblar:")

        for book in self.books:
            if book.status == "Mavjud":
                print("-", book.name)

    def borrow_book(self, book_name):
        if len(self.student_books) >= 3:
            print("Siz 3 ta kitob olgansiz!")
            return

        for book in self.books:
            if book.name == book_name:
                if book.status == "Mavjud":
                    book.status = "Olingan"
                    self.student_books.append(book_name)
                    print("Kitob olindi!")
                else:
                    print("Bu kitob allaqachon olingan!")
                return

        print("Bunday kitob yo'q!")

    def return_book(self, book_name):
        if book_name in self.student_books:
            self.student_books.remove(book_name)

            for book in self.books:
                if book.name == book_name:
                    book.status = "Mavjud"

            print("Kitob qaytarildi!")
        else:
            print("Sizda bu kitob yo'q!")


student = input("O'quvchi ismingizni kiriting: ")

library = Library()

while True:
    print("\nSalom,", student)

    library.show_books()

    print("\n1 - Kitob olish")
    print("2 - Kitob qaytarish")
    print("3 - Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        book = input("Qaysi kitobni olasiz: ")
        library.borrow_book(book)

    elif choice == "2":
        book = input("Qaysi kitobni qaytarasiz: ")
        library.return_book(book)

    elif choice == "3":
        print("Xayr,", student)
        break

    else:
        print("Noto'g'ri tanlov!")
 
########################################################################################3
# class Order:
#     def __init__(self):
#         self.foods = []
#         self.total = 0

#     def add_food(self, name, price):
#         self.foods.append(name)
#         self.total += price

#     def show_total(self):
#         if self.total > 100000:
#             delivery = 0
#         else:
#             delivery = 15000

#         print("Taomlar:", self.foods)
#         print("Taomlar narxi:", self.total, "so'm")
#         print("Yetkazib berish:", delivery, "so'm")
#         print("Umumiy:", self.total + delivery, "so'm")


# order = Order()

# son = int(input("Nechta taom olasiz: "))

# for i in range(son):
#     name = input("Taom nomini kiriting: ")
#     price = int(input("Taom narxini kiriting: "))

#     order.add_food(name, price)

# order.show_total()