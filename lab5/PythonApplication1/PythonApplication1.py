a = int(input("Введите число а"))
b = int(input("Введите число b"))
result = ["NO", "YES"][a % b == 0]
print(result)
