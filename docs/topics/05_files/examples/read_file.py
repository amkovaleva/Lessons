"""
Пример 1: Чтение файлов
Файл: read_file.py
Описание: Демонстрация чтения файлов разными способами.
"""

# Создадим тестовый файл
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("Первая строка\n")
    f.write("Вторая строка\n")
    f.write("Третья строка\n")

# Способ 1: read() — весь файл
print("=== read() ===")
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)

# Способ 2: readlines() — список строк
print("=== readlines() ===")
with open("test.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
for line in lines:
    print(f"  {line.strip()}")

# Способ 3: построчное чтение
print("=== построчное чтение ===")
with open("test.txt", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"  Строка {i}: {line.strip()}")

# Очистка
import os
os.remove("test.txt")
