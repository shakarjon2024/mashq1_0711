# 1 - misol
royxat = input("Ro'yxatni kiriting: ").split()
teskari = list(reversed(royxat))
print("Teskari:", teskari)

# 2 - misol
import operator

ops = {'+': operator.add, '-': operator.sub, '*': operator.mul, '/': operator.truediv}

a = float(input("a = "))
op = input("amal (+-*/): ")
b = float(input("b = "))

try:
    natija = ops[op](a, b)
    print(f"Natija: {natija}")
except ZeroDivisionError:
    print("Nolga bo'lish mumkin emas!")
except KeyError:
    print("Noto'g'ri amal!")

# 3 - misol
matn = input("Matn kiriting: ")
print(f"So'zlar soni: {len(matn.split())}")

# 4 - misol
royxat = list(map(int, input("Ro'yxatni kiriting: ").split()))
natija = [x*2 if x%2==0 else x for x in royxat]
print(natija)

# 5 - misol
lugat = eval(input("Lug'at kiriting (masalan, {'a':1, 'b':2}): "))
kalitlar = list(lugat.keys())
print("Kalitlar:", kalitlar)
