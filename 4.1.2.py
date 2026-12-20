
n = int(input("Введите N: "))

arr = []
for i in range(n):
    arr.append(float(input(f"Введите число {i+1}: ")))

arr.sort()
print("Массив по возрастанию:", arr)
