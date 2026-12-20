price = float(input("Цена 1 кг конфет: "))

for kg in range(1, 11):
    print(f"{kg} кг — {price * kg:.2f} руб.")
