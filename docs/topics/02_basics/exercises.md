# Упражнения: Основы Python

## Задание 1: Конвертер валют

Напишите программу, которая конвертирует рубли в доллары по заданному курсу.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
rubles = float(input("Введите сумму в рублях: "))
rate = 90.0  # курс доллара
dollars = rubles / rate
print(f"{rubles} рублей = {dollars:.2f} долларов")
```

</details>

## Задание 2: Проверка чётности

Попросите пользователя ввести число и сообщите, чётное оно или нечётное.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
number = int(input("Введите число: "))
if number % 2 == 0:
    print("Число чётное")
else:
    print("Число нечётное")
```

</details>

## Задание 3: Площадь прямоугольника

Введите стороны прямоугольника и вычислите площадь и периметр.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
a = float(input("Сторона a: "))
b = float(input("Сторона b: "))
area = a * b
perimeter = 2 * (a + b)
print(f"Площадь: {area}, Периметр: {perimeter}")
```

</details>

---

[← Операторы](operators.md) | [→ Условные операторы →](../03_control_flow/exercises.md)
