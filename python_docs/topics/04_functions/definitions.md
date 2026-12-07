# Определение функций

## Базовый синтаксис

```python
def greet(name):
    """Приветствие пользователя"""
    return f"Привет, {name}!"

# Вызов функции
message = greet("Алексей")
print(message)
```

## Аргументы по умолчанию

```python
def power(base, exponent=2):
    return base ** exponent

print(power(3))     # 9 (степень по умолчанию)
print(power(3, 3))  # 27
```

## *args и **kwargs

```python
# *args — неограниченное количество позиционных аргументов
def total(*args):
    return sum(args)

print(total(1, 2, 3))       # 6
print(total(10, 20, 30, 40))  # 100

# **kwargs — неограниченное количество именованных аргументов
def info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

info(name="Алекс", age=25, city="Москва")
```

## Lambda-функции

```python
# Анонимная функция
square = lambda x: x ** 2
print(square(5))  # 25

# Сортировка по ключу
students = [("Алекс", 20), ("Мария", 18), ("Иван", 22)]
students.sort(key=lambda x: x[1])
```

## Типизация (type hints)

```python
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str) -> str:
    return f"Привет, {name}!"
```

---

[← Функции](index.md) | [Область видимости →](scope.md)
