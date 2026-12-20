import math

x = float(input("Введите x: "))
t = float(input("Введите t: "))

numerator = 9 * math.pi * t + 10 * math.cos(x)
denominator = math.sqrt(t) - abs(math.sin(t))
Z = numerator / denominator * math.exp(x)

print(f"Z = {Z:.2f}")
