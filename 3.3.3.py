a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третье число: "))

result = []
for n in (a, b, c):
    if 1 <= n <= 3:
        result.append(n)

print("Числа из интервала [1,3]:", result)
