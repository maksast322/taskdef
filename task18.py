number = int(input("Введите трехзначное число: "))
num1 = number // 100
num2 = (number // 10) % 10
num3 = number % 10
print(num1, num2, num3)
new_number = input("Введите трехзначное число: ")
print(new_number[0], new_number[1], new_number[2])
print(new_number[0], new_number[2], new_number[1])
print(new_number[2], new_number[1], new_number[0])
print(new_number[2], new_number[0], new_number[1])
print(new_number[1], new_number[0], new_number[2])
print(new_number[1], new_number[2], new_number[0])
