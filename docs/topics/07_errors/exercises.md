# Упражнения: Обработка ошибок

## Задание 1: Безопасный ввод

Создайте программу, которая запрашивает числа до корректного ввода.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
while True:
    try:
        number = int(input("Введите целое число: "))
        print(f"Вы ввели: {number}")
        break
    except ValueError:
        print("Ошибка: введите целое число!")
```

</details>

## Задание 1: Калькулятор с обработкой

Напишите калькулятор, который не падает при ошибках.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Ошибка: деление на ноль"
    except TypeError:
        return "Ошибка: некорректные типы"

print(safe_divide(10, 3))
print(safe_divide(10, 0))
print(safe_divide("10", 3))
```

</details>

---

[← try/except](try_except.md) | [→ Стандартная библиотека →](../08_standard_lib/exercises.md)
