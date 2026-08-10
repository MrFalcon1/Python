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
n = int(input("Mehmonlar sonini kiriting: "))

mehmonlar = []
for i in range(n):
    ism = input(f"{i+1}-mehmon ismini kiriting: ")
    mehmonlar.append(ism)

print(f"Jami mehmonlar soni: {len(mehmonlar)}")
if mehmonlar:
    print(f"Birinchi mehmon: {mehmonlar[0]}")
    print(f"Oxirgi mehmon: {mehmonlar[-1]}")