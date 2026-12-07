"""
Пример 2: Запись файлов
Файл: write_file.py
Описание: Демонстрация записи в файлы и JSON.
"""

import os
import json

# Запись текста (перезапись)
print("=== Запись текста ===")
lines = ["Привет, мир!", "Это тестовый файл", "Python — отличный язык"]

with open("output.txt", "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")

print("Файл создан")

# Добавление в конец
with open("output.txt", "a", encoding="utf-8") as f:
    f.write("Добавленная строка\n")

print("Строка добавлена")

# Работа с JSON
print("\n=== JSON ===")
data = {
    "name": "Алексей",
    "age": 25,
    "hobbies": ["Python", "музыка", "спорт"]
}

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("JSON файл создан")

# Чтение JSON
with open("data.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(f"Имя: {loaded['name']}")
print(f"Хобби: {', '.join(loaded['hobbies'])}")

# Очистка
os.remove("output.txt")
os.remove("data.json")
