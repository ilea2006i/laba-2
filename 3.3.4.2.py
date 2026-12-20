total = 0
count = 0

while True:
    n = int(input("Введите число (0 — конец): "))
    if n == 0:
        break
    total += n
    count += 1

print("Сумма:", total)
print("Количество:", count)
