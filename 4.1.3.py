
n = int(input("Введите N: "))

total = 0
for i in range(1, n + 1):
    term = 1 / i          # гармонический ряд 1, 1/2, 1/3, ...
    total += term
    print(f"Член {i}: {term:.4f} | Сумма: {total:.4f}")

print(f"Итоговая сумма: {total:.4f}")
