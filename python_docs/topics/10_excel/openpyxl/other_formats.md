# Другие форматы

openpyxl работает **только с `.xlsx`**. Для других форматов используются отдельные библиотеки.

## .csv — встроенный модуль `csv`

```python
import csv

# Чтение
with open("data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# С заголовками
with open("data.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["Имя"], row["Возраст"])

# Запись
data = [
    ["Имя", "Возраст", "Город"],
    ["Алексей", 25, "Москва"],
]

with open("output.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)
```

## .xls — библиотеки `xlrd` и `xlwt`

```bash
pip install xlrd xlwt
```

```python
# Чтение .xls
import xlrd

wb = xlrd.open_workbook("old_file.xls")
ws = wb.sheet_by_index(0)
print(ws.cell_value(0, 0))

for row_idx in range(ws.nrows):
    print(ws.row_values(row_idx))

# Запись .xls
import xlwt

wb = xlwt.Workbook()
ws = wb.add_sheet("Лист 1")
ws.write(0, 0, "Имя")
ws.write(0, 1, "Возраст")
ws.write(1, 0, "Алексей")
ws.write(1, 1, 25)
wb.save("output.xls")
```

---

[← Форматирование](formatting.md) | [pandas →](../pandas/pandas.md)
