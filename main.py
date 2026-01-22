#1-masala
n = int(input("n ni kiriting: "))
yigindi = 0

for i in range(1, n + 1):
    yigindi += i

print("Yig‘indi:", yigindi)

#2-masala
yosh = int(input("Yoshingizni kiriting: "))

if yosh >= 18:
    print("Kirish mumkin")
else:
    print("Kirish mumkin emas")

#3-masala
son = int(input("Son kiriting: "))
print("Kvadrati:", son ** 2)

#4-masala
son = int(input("Son kiriting: "))

if son % 2 == 0:
    print("Juft son")
else:
    print("Toq son")
