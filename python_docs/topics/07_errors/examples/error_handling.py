"""
Пример: Обработка ошибок
Файл: error_handling.py
Описание: Демонстрация try/except и пользовательских исключений.
"""


# Безопасное деление
def safe_divide(a, b):
    """Безопасное деление с обработкой ошибок"""
    try:
        result = a / b
    except ZeroDivisionError:
        print("Ошибка: деление на ноль!")
        return None
    except TypeError:
        print("Ошибка: некорректные типы!")
        return None
    else:
        return result
    finally:
        print(f"  Вычисление: {a} / {b}")


print(safe_divide(10, 3))   # 3.333...
print(safe_divide(10, 0))   # None
print(safe_divide("10", 3)) # None


# Безопасное преобразование
def parse_age(text):
    """Преобразование возраста с обработкой ошибок"""
    try:
        age = int(text)
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным")
        return age
    except ValueError as e:
        print(f"Ошибка ввода: {e}")
        return None


print(parse_age("25"))    # 25
print(parse_age("abc"))   # None
print(parse_age("-5"))    # None


# Пользовательское исключение
class InsufficientFundsError(Exception):
    """Недостаточно средств на счёте"""
    pass


def withdraw(balance, amount):
    """Списание со счёта"""
    if amount > balance:
        raise InsufficientFundsError(
            f"Нужно: {amount}, на счёте: {balance}"
        )
    return balance - amount


try:
    balance = 100
    new_balance = withdraw(balance, 150)
except InsufficientFundsError as e:
    print(f"Ошибка: {e}")
