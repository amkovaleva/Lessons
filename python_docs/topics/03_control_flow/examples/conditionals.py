"""
Пример 1: Условные операторы
Файл: conditionals.py
Описание: Демонстрация if/elif/else и match-case.
"""

# Базовое условие
score = 85

if score >= 90:
    grade = "Отлично (A)"
elif score >= 80:
    grade = "Хорошо (B)"
elif score >= 70:
    grade = "Удовлетворительно (C)"
else:
    grade = "Неудовлетворительно (F)"

print(f"Ваша оценка: {grade}")

# Тернарный оператор
age = 20
status = "Совершеннолетний" if age >= 18 else "Несовершеннолетний"
print(f"Статус: {status}")

# Match-case (Python 3.10+)
day = "Saturday"
match day:
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Рабочий день")
    case "Saturday" | "Sunday":
        print("Выходной!")
    case _:
        print("Неизвестный день")
