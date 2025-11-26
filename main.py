# This is a sample Python script.
from logging import info

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# 1
# x = 10
# print(x)

# 2
# ism = "Mansur"
# print(ism)

# 3
# a, b, c = 1, 2, 3
# print(a, b, c)

# 4
# x = 5
# y = float(x)
# print(y)

# 5
# son = input("Son kiriting: ")
# sonint = int(son)
# print("Qiymat:", sonint)
# print("Turi:", type(sonint))

# 6
# a = int(input("a ni kiriting: "))
# b = int(input("b ni kiriting: "))
# print("Yig'indi:", a + b)
# print("Ko'paytma:", a * b)

# 7
# a = 7
# b = 3
# print(a // b)
# print(a % b)

# 8
# x = "Hello"
# y = "World"
# natija = x + " " + y
# print(natija)

# 9
# s = "Python"
# uchinchi = s[2]
# yangi_satr = uchinchi
# print(uchinchi)
# print("Yangi satr:", yangi_satr)

# 10
# ism = input("Ismingiz: ")
# yosh = input("Yoshingiz: ")
# print(f"Ismingiz: {ism}, Yoshingiz: {yosh}")

# 11
# print("Birinchi qator\nIkkinchi qator")

# 12
# s = " hello "
# natija = s.strip()
# print("Oldin: [" + s + "]")
# print("Keyin: [" + natija + "]")

# 13
# p = True
# q = False
# print("p & q =", p and q)
# print("p | q =", p or q)
# print("not p =", not p)

# 14
# son = int(input("Son kiriting: "))
#
# if son > 0:
#     print("Musbat")
# elif son < 0:
#     print("Manfiy")
# else:
#     print("Nol")

# 15
# son = int(input("Son kiriting: "))
# if son % 2 == 0:
#     print("Juft")
# else:
#     print("Toq")

# 16
# baho = int(input("Bahoni kiriting (0-100): "))
# if baho >= 90:
#     print("A")
# elif baho >= 80:
#     print("B")
# elif baho >= 70:
#     print("C")
# elif baho >= 60:
#     print("D")
# else:
#     print("F")

# 17
# lst = [5, 10, 15]
# print(len(lst))
# print(lst[0])

# 18
# lst = [1, 2, 3]
# lst.append(4)
# lst.insert(1, 10)
# print(lst)

# 19
# lst = [1, 2, 3, 4, 2]
# lst.pop(2)      # indeks bo‘yicha o‘chiradi
# lst.remove(2)   # qiymat bo‘yicha o‘chiradi
# print(lst)

# 20 elementlarni 2 ga ko‘paytirish
# lst = [1, 2, 3, 4]
# new_lst = []
#
# for x in lst:
#     new_lst.append(x * 2)
#
# print(new_lst)

# 21 faqat juft sonlar
# lst = [1, 2, 3, 4, 5, 6]
# juftlar = [x for x in lst if x % 2 == 0]
# print(juftlar)

# 22 zip bilan ism+yosh chiqarish
# names = ["Ali", "Vali", "Olim"]
# ages = [20, 25, 30]
#
# for n, a in zip(names, ages):
#     print(n, a)

# 23 Ro‘yxatni teskari qilish
# lst = [1, 2, 3, 4]
# lst.reverse()
# print(lst)

# 24 break va continue
# for i in range(1, 10):
#     if i == 5:
#         continue
#     if i == 8:
#         break
#     print(i)

# 25
# i = 1
# while i <= 10:
#     print(i)
#     i += 1

# 26
# while True:
#     son = int(input("Son kiriting (0 — to‘xtatadi): "))
#     if son == 0:
#         break
#     print("Kiritilgan:", son)

# 27
# for i in range(3):
#     for j in range(3):
#         print("*", end=" ")
#     print()

# 28 Takrorlangan elementlarni set ga o‘tkazish
# lst = [1, 2, 2, 3, 3, 4]
# takror_yuq = set(lst)
# print(takror_yuq)

# 29  To‘plamlar amallari: intersection, union, difference
# A = {1, 2, 3}
# B = {3, 4, 5}
#
# print(A.intersection(B))
# print(A.union(B))
# print(A.difference(B))

# 30
# t = (1, 2, 3)
# print(t)
#
# t[0] = 10  # desak xato beradi
# print(t)

# 30-50 savollarga javoblar
# 1
# ism = input("Ismingiz: ")
# yosh = input("Yoshingiz: ")
# info = {"ism": ism, "yosh": yosh}
# # yangi kalit-qiymat
# info["manzil"] = "Toshkent"
# print(info)

# 2
# malumot = {
#     "ism": "Ali",
#     "yosh": 25
# }
#
# kalit = input("Kalitni kiriting: ")
# qiymat = input("Qiymatni kiriting: ")
#
# malumot[kalit] = qiymat
#
# print("Yangilangan lug‘at:", malumot)
