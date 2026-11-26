# Упражнения: Работа с Excel

## Задание 1: Расписание (openpyxl)

Создайте Excel-файл с расписанием занятий на неделю с форматированием.

<details>
<summary>Показать решение</summary>

```python
# examples/solution_openpyxl.py
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

wb = Workbook()
ws = wb.active
ws.title = "Расписание"

# Заголовок
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

days = ["Пн", "Вт", "Ср", "Чт", "Пт"]
ws.append(["Время"] + days)

for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill

schedule = [
    ["09:00", "Математика", "Python", "Физика", "Python", "Математика"],
    ["11:00", "Python", "Физика", "Python", "Математика", "Физика"],
]

for row in schedule:
    ws.append(row)

wb.save("schedule.xlsx")
```

</details>

## Задание 2: Анализ оценок (pandas)

Прочитайте Excel и посчитайте средний балл по группам.

<details>
<summary>Показать решение</summary>

```python
# examples/solution_pandas.py
import pandas as pd

df = pd.read_excel("students.xlsx")

# Средний балл по группам
print(df.groupby("Группа")["Балл"].mean())

# Лучший студент
best = df.loc[df["Балл"].idxmax()]
print(f"Лучший: {best['Имя']} ({best['Балл']})")
```

</details>

## Задание 3: Отчёт с форматированием

Создайте отчёт с цветовой индикацией (openpyxl).

<details>
<summary>Показать решение</summary>

```python
# examples/solution_report.py
from openpyxl import Workbook
from openpyxl.styles import PatternFill

wb = Workbook()
ws = wb.active

ws.append(["Студент", "Балл", "Статус"])

good_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
bad_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")

for name, score in [("Алексей", 4.5), ("Мария", 3.0), ("Иван", 2.5)]:
    status = "Отлично" if score >= 4.0 else ("Удовл." if score >= 3.0 else "Неуд.")
    ws.append([name, score, status])

    if score >= 4.0:
        ws.cell(row=ws.max_row, column=3).fill = good_fill
    else:
        ws.cell(row=ws.max_row, column=3).fill = bad_fill

wb.save("report.xlsx")
```

</details>

---

[← pandas](pandas/pandas.md)
