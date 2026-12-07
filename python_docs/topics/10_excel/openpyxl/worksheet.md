# Worksheet

Класс `Worksheet` представляет один лист Excel.

## Свойства Worksheet

| Свойство | Тип | Описание |
|----------|-----|----------|
| `ws.title` | `str` | Имя листа |
| `ws.dimensions` | `Dimension` | Диапазон ячеек (`A1:D10`) |
| `ws.max_row` | `int` | Номер последней строки |
| `ws.max_column` | `int` | Номер последнего столбца |
| `ws.min_row` | `int` | Номер первой строки |
| `ws.min_column` | `int` | Номер первого столбца |
| `ws.rows` | `iterator` | Итератор по строкам |
| `ws.columns` | `iterator` | Итератор по столбцам |
| `ws.parent` | `Workbook` | Ссылка на книгу |

## Методы Worksheet

| Метод | Описание |
|-------|----------|
| `ws.cell(row, column, value)` | Получить/создать ячейку |
| `ws.append(values)` | Добавить строку в конец |
| `ws.iter_rows(...)` | Итератор по строкам (диапазон) |
| `ws.iter_cols(...)` | Итератор по столбцам (диапазон) |
| `ws.delete_rows(idx, amount)` | Удалить строки |
| `ws.delete_cols(idx, amount)` | Удалить столбцы |
| `ws.insert_rows(idx, amount)` | Вставить строки |
| `ws.insert_cols(idx, amount)` | Вставить столбцы |
| `ws.merge_cells(range_string)` | Объединить ячейки |
| `ws.unmerge_cells(range_string)` | Разъединить ячейки |

## Доступ к ячейкам

```python
from openpyxl import load_workbook

wb = load_workbook("data.xlsx")
ws = wb.active

# По координатам (A1, B2, C3)
print(ws["A1"])              # Ячейка A1
print(ws["A1"].value)        # Значение

# По номерам строки и столбца
print(ws.cell(row=1, column=1))        # Ячейка A1
print(ws.cell(row=1, column=1).value)  # Значение

# Создание/изменение ячейки
ws["B2"] = "Новое значение"
ws.cell(row=3, column=2, value=42)

# Границы диапазона
print(ws.max_row)       # 100
print(ws.max_column)    # 5
print(ws.dimensions)    # "A1:E100"
```

## Перебор ячеек

```python
# По строкам
for row in ws.rows:
    for cell in row:
        print(cell.value)

# По столбцам
for col in ws.columns:
    for cell in col:
        print(cell.value)

# Диапазон с values_only
for row in ws.iter_rows(min_row=2, max_row=10, min_col=1, max_col=3, values_only=True):
    print(row)  # кортеж значений

# Только значения
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)
```

## Добавление и удаление данных

```python
# Добавить строку
ws.append(["Алексей", 25, "Москва"])

# Вставить строки (сдвигает существующие вниз)
ws.insert_rows(3, 2)  # Вставить 2 строки перед 3-й

# Удалить строки
ws.delete_rows(3, 2)  # Удалить 2 строки с 3-й

# Вставить/удалить столбцы
ws.insert_cols(2, 1)  # Вставить 1 столбец перед B
ws.delete_cols(3, 1)  # Удалить 1 столбец с C
```

## Объединение ячеек

```python
# Объединить диапазон
ws.merge_cells("A1:C1")        # A1:C1
ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=3)

# Разъединить
ws.unmerge_cells("A1:C1")
# или
ws.unmerge_cells(start_row=1, start_column=1, end_row=1, end_column=3)
```

## Настройка листа

```python
# Название
ws.title = "Студенты"

# Цвет вкладки
ws.sheet_properties.tabColor = "FF0000"  # Красный

# Закрепление панелей
ws.freeze_panes = "B2"  # Закрепить строку и столбец до B2

# Автофильтр
ws.auto_filter.ref = ws.dimensions  # Фильтр на весь диапазон

# Размер столбцов
ws.column_dimensions["A"].width = 20
ws.column_dimensions["B"].width = 15

# Размер строк
ws.row_dimensions[1].height = 30
```

## Работа с диапазонами

```python
from openpyxl import load_workbook

wb = load_workbook("data.xlsx")
ws = wb.active

# Срез диапазона
range_cells = ws["A1:C5"]  # Кортеж кортежей

# Перебор
for row in range_cells:
    for cell in row:
        print(cell.value)

# values_only — только значения
for row in ws["A1:C5"].values:
    print(row)  # кортеж значений

# Заголовки как ключи
headers = [cell.value for cell in ws[1]]
for row in ws.iter_rows(min_row=2, values_only=True):
    record = dict(zip(headers, row))
    print(record)
```

---

[← Workbook](workbook.md) | [Cell →](cell.md)
