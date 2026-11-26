# try/except

## Базовый синтаксис

```python
try:
    # Код, который может вызвать ошибку
    result = 10 / 0
except ZeroDivisionError:
    # Обработка конкретной ошибки
    print("Деление на ноль!")
```

## Несколько except

```python
try:
    number = int(input("Введите число: "))
    result = 10 / number
except ValueError:
    print("Это не число!")
except ZeroDivisionError:
    print("На ноль делить нельзя!")
except Exception as e:
    print(f"Неожиданная ошибка: {e}")
```

## else и finally

```python
try:
    file = open("data.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("Файл не найден")
else:
    # Выполняется, если ошибок не было
    print(f"Прочитано: {len(content)} символов")
finally:
    # Выполняется всегда
    print("Операция завершена")
```

## Создание собственных исключений

```python
class InsufficientFundsError(Exception):
    """Исключение: недостаточно средств"""
    pass


def withdraw(amount):
    balance = 100
    if amount > balance:
        raise InsufficientFundsError(f"Нужно: {amount}, есть: {balance}")
    return balance - amount


try:
    withdraw(150)
except InsufficientFundsError as e:
    print(e)
```

---

[← Обработка ошибок](index.md) | [Упражнения →](exercises.md)
