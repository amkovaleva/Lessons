# Упражнения: Функции

## Задание 1: Функция проверки числа

Напишите функцию, которая проверяет, является ли число простым.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Проверка
for num in range(1, 21):
    if is_prime(num):
        print(num, end=" ")
```

</details>

## Задание 2: Функция-калькулятор

Создайте функцию с операциями +, -, *, /.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
def calculator(a, b, operation="+"):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "Ошибка: деление на ноль"
        return a / b

print(calculator(10, 5, "*"))  # 50
```

</details>

## Задание 3: Палиндром

Напишите функцию, проверяющую, является ли строка палиндромом.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]

print(is_palindrome("Коза на озике"))  # True
```

</details>

---

[← Область видимости](scope.md) | [→ Файлы →](../05_files/exercises.md)
