chislo = int(input("Введите четырехзначное число: "))
a = chislo // 1000
b = (chislo // 100) % 10
c = (chislo // 10) % 10
d = chislo % 10

print(a + b + c + d)
print(a * b * c * d)
