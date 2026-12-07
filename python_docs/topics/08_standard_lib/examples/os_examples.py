"""
Пример 1: Модуль os
Файл: os_examples.py
Описание: Демонстрация работы с файловой системой.
"""

import os
from pathlib import Path

# Текущая директория
print(f"Текущая директория: {os.getcwd()}")

# Список файлов
print("\nФайлы в директории:")
for item in os.listdir("."):
    if os.path.isfile(item):
        size = os.path.getsize(item)
        print(f"  {item}: {size} байт")

# pathlib — современный подход
print("\n=== pathlib ===")
p = Path(__file__)
print(f"Имя файла: {p.name}")
print(f"Расширение: {p.suffix}")
print(f"Имя без расширения: {p.stem}")
print(f"Родительская папка: {p.parent}")

# Создание временной директории
temp_dir = Path("temp_example")
temp_dir.mkdir(exist_ok=True)
(temp_dir / "test.txt").write_text("Привет из tempfile!")
print(f"\nСоздан файл: {temp_dir / 'test.txt'}")
print(f"Содержимое: {(temp_dir / 'test.txt').read_text()}")

# Очистка
import shutil
shutil.rmtree(temp_dir)
print("Директория удалена")
