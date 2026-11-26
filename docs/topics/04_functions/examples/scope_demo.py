"""
Пример 2: Область видимости
Файл: scope_demo.py
Описание: Демонстрация global и local переменных.
"""

# Global переменная
counter = 0


def increment():
    """Увеличение глобального счётчика"""
    global counter
    counter += 1


def get_counter():
    """Получение текущего значения счётчика"""
    return counter


# Используем функцию
increment()
print(f"Счётчик: {get_counter()}")  # 1

increment()
print(f"Счётчик: {get_counter()}")  # 2


# Локальная переменная
def example():
    local_var = "Я локальная"
    print(local_var)


example()
# print(local_var)  # Ошибка!
