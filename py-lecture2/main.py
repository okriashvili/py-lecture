# print("hello world")
# a = float(input("ციფრი"))
# b = float(input("ციფრი"))
#
# if a > b:
#     print("a is greater than b")
# elif a < b:
#     print("b is greater than a")
# else:
#     print("a equals b")
#
# i = 0
# while i < 10:
#     print(i)
#     i +=1
#
#

# n = 0
# while True:
#     num = int(input("input your number: "))
#     if num > 0:
#         n += num
#         print(n)
#     elif num < 0 :
#         print("no negative number")
#         continue
#     else:
#         break



for i in range(0, 10, 2):
    print("hello world")




# a, b = 5, 6
# name = input("saxeli:")
# char = input("char:")
# print(char not in name)


x = [5, 6, 7, 2]
print(5 in x)


y = "545326"
print("6" in y)

a = [5]
b = [5]
c = [5]
print(a is b)
# is ოპერატორი ადარებს ცვლადების მისამართებს / ხოლო == ორი ტოლობა ადარებს მათ მნიშვნელობას

name = "makho"
for i in range(5):
    print(f"{i} = {name}")


import  random
number = random.randint(1, 10)
# randint - 10ის ჩათვლით ბეჭდავს
number1 = random.randrange(1, 10)
# randrange - 10მდე ბეჭდავს
number2 = random.random()
# random.random ათწილადებს ბეჭდავს 0დან 1მდე - მას არ სჭირდება დიაპაზონი
print(number2)


from random import randint
print(randint(1, 11))
# ამ მეთოდით კი, randint- წინ არ სჭირდება random ის გაწერა :
# რადგანაც randomიდან ვიძახებთ randintს fromით




# ჩადგმული for ციკლები / forში for ციკლი
for i in range(1, 5):
    for j in range(1, 5):
        print({j})



