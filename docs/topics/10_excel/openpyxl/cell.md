# Cell

Класс `Cell` представляет одну ячейку Excel.

## Свойства Cell

| Свойство | Тип | Описание |
|----------|-----|----------|
| `cell.value` | `any` | Значение ячейки |
| `cell.row` | `int` | Номер строки |
| `cell.column` | `int` | Номер столбца |
| `cell.coordinate` | `str` | Координата (`"A1"`, `"B2"`) |
| `cell.column_letter` | `str` | Буква столбца (`"A"`, `"B"`) |
| `cell.data_type` | `str` | Тип данных |
| `cell.number_format` | `str` | Формат числа |
| `cell.font` | `Font` | Шрифт |
| `cell.fill` | `PatternFill` | Закраска фона |
| `cell.border` | `Border` | Границы |
| `cell.alignment` | `Alignment` | Выравнивание |
| `cell.comment` | `Comment` | Комментарий ячейки |
| `cell.hyperlink` | `str` | Гиперссылка |

## Типы данных (data_type)

| Код | Тип | Описание |
|-----|-----|----------|
| `'s'` | `str` | Строка |
| `'n'` | `int` / `float` | Число |
| `'b'` | `bool` | Логическое |
| `'d'` | `datetime` | Дата/время |
| `'e'` | `str` | Ошибка (`#DIV/0!`) |
| `'inlineStr'` | `str` | Строка с форматированием |

## Примеры использования

```python
from openpyxl import load_workbook

wb = load_workbook("data.xlsx")
ws = wb.active

# Получение ячейки
cell = ws["A1"]
cell = ws.cell(row=1, column=1)

# Значение
print(cell.value)

# Координаты
print(cell.coordinate)      # "A1"
print(cell.row)             # 1
print(cell.column)          # 1
print(cell.column_letter)   # "A"

# Тип данных
print(cell.data_type)       # 's' (строка)

# Установка значения
cell.value = 42
ws["B2"] = "Текст"

# Формат числа
cell.number_format = "0.00"
cell.number_format = "DD.MM.YYYY"
cell.number_format = "#,##0.00"

# Установка шрифта
from openpyxl.styles import Font
cell.font = Font(bold=True, italic=True, color="FF0000", size=14)

# Закраска фона
from openpyxl.styles import PatternFill
cell.fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")

# Границы
from openpyxl.styles import Border, Side
thin = Side(style="thin")
cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)

# Выравнивание
from openpyxl.styles import Alignment
cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Комментарий
cell.comment = ws.add_comment("Комментарий", cell.coordinate)

# Гиперссылка
cell.hyperlink = "https://python.org"
```

## Создание ячейки с форматированием

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime

wb = Workbook()
ws = wb.active

# Ячейка с заголовком
header_font = Font(bold=True, size=12, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

cell = ws["A1"]
cell.value = "Имя студента"
cell.font = header_font
cell.fill = header_fill
cell.alignment = Alignment(horizontal="center")

# Ячейка с числом и форматом
num_cell = ws["B1"]
num_cell.value = 4.5
num_cell.number_format = "0.00"

# Ячейка с датой
date_cell = ws["C1"]
date_cell.value = datetime.now()
date_cell.number_format = "DD.MM.YYYY HH:MM"

wb.save("cells.xlsx")
```

---

[← Worksheet](worksheet.md) | [Операции с файлами →](operations.md)
