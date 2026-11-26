"""
Пример 2: Циклы
Файл: loops.py
Описание: Демонстрация for и while циклов.
"""

# Цикл for с range()
print("Числа от 1 до 5:")
for i in range(1, 6):
    print(i, end=" ")
print()

# Перебор списка
fruits = ["яблоко", "банан", "вишня"]
print("\nСписок фруктов:")
for fruit in fruits:
    print(f"  - {fruit}")

# enumerate()
print("\nФрукты с индексами:")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# while цикл
print("\nОбратный отсчёт:")
count = 5
while count > 0:
    print(f"  {count}...")
    count -= 1
print("  Поехали!")

# break и continue
print("\nЧисла от 1 до 10 (пропуск 5 и 7):")
for i in range(1, 11):
    if i == 5 or i == 7:
        continue
    if i == 9:
        break
    print(i, end=" ")
print()
