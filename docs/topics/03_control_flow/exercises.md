# Упражнения: Управление потоком

## Задание 1: Таблица умножения

Выведите таблицу умножения для числа, которое вводит пользователь.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
number = int(input("Введите число: "))
for i in range(1, 11):
    print(f"{number} × {i} = {number * i}")
```

</details>

## Задание 2: Факториал

Вычислите факториал числа N.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
n = int(input("Введите число N: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"{n}! = {factorial}")
```

</details>

## Задание 3: Числа Фибоначчи

Выведите первые N чисел Фибоначчи.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
n = int(input("Сколько чисел Фибоначчи: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
```

</details>

---

[← Циклы](loops.md) | [→ Определения функций →](../04_functions/exercises.md)
