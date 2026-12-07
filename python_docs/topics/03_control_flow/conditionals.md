# Условные операторы

## if / elif / else

```python
age = 20

if age < 18:
    print("Несовершеннолетний")
elif age < 65:
    print("Взрослый")
else:
    print("Пожилой человек")
```

## Вложенные условия

```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Оценка: {grade}")
```

## Тернарный оператор

Короткая запись условия в одну строку:

```python
age = 20
status = "взрослый" if age >= 18 else "несовершеннолетний"
print(status)
```

## Match-case (Python 3.10+)

```python
day = "Monday"

match day:
    case "Monday":
        print("Начало недели")
    case "Friday":
        print("Почти выходные!")
    case "Saturday" | "Sunday":
        print("Выходные")
    case _:
        print("Обычный день")
```

---

[← Управление потоком](index.md) | [Циклы →](loops.md)
