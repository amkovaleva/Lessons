# Упражнения: Введение в Python

## Задание 1: Приветствие

Напишите программу, которая запрашивает имя пользователя и выводит приветствие.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
name = input("Введите ваше имя: ")
print(f"Привет, {name}!")
```

</details>

## Задание 2: Калькулятор возраста

Попросите пользователя ввести год рождения и выведите примерный возраст.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
year = int(input("Введите год рождения: "))
age = 2025 - year
print(f"Вам примерно {age} лет")
```

</details>

---

[← Введение в Python](index.md) | [→ Основы Python →](../02_basics/exercises.md)
