
s = input("Введите текст: ")

words = s.split()
result = [w for w in words if w.lower().endswith("я")]

print("Слова, оканчивающиеся на 'я':")
for w in result:
    print(w)

print("Количество:", len(result))
