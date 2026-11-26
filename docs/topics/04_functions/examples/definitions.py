"""
Пример 1: Определение функций
Файл: definitions.py
Описание: Демонстрация создания и вызова функций.
"""


def greet(name: str) -> str:
    """Приветствие пользователя"""
    return f"Привет, {name}!"


print(greet("Алексей"))
print(greet("Мария"))


# Аргументы по умолчанию
def power(base: float, exponent: int = 2) -> float:
    """Возведение в степень"""
    return base ** exponent


print(power(3))      # 9
print(power(2, 10))  # 1024


# *args — неограниченное количество аргументов
def average(*args):
    """Среднее значение"""
    if not args:
        return 0
    return sum(args) / len(args)


print(average(1, 2, 3, 4, 5))  # 3.0


# Lambda-функция
square = lambda x: x ** 2
print(f"Квадрат 7: {square(7)}")  # 49
