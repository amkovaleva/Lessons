"""
Пример 2: Модуль sys и другие
Файл: sys_examples.py
Описание: Демонстрация работы с sys и полезными модулями.
"""

import sys
import random
import string
from datetime import datetime

# Версия Python
print(f"Python version: {sys.version}")

# Аргументы командной строки
print(f"Аргументы: {sys.argv}")

# Генератор паролей
def generate_password(length=12):
    """Генерация случайного пароля"""
    chars = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(chars) for _ in range(length))


print(f"\nПароль (12 символов): {generate_password(12)}")
print(f"Пароль (16 символов): {generate_password(16)}")

# Работа с datetime
print(f"\nСейчас: {datetime.now()}")
print(f"Дата: {datetime.now().strftime('%d.%m.%Y')}")

# Random
print(f"\nСлучайное число: {random.randint(1, 100)}")
print(f"Случайный элемент: {random.choice(['Python', 'Java', 'C++'])}")
random.shuffle(lst := [1, 2, 3, 4, 5])
print(f"Перемешанный: {lst}")
