# Форматирование

## Font — шрифт

```python
from openpyxl.styles import Font

# Все параметры
font = Font(
    name="Calibri",      # Имя шрифта (по умолчанию "Calibri")
    size=12,             # Размер в пунктах
    bold=True,           # Жирный
    italic=False,        # Курсив
    underline="single",  # Подчёркивание: "single", "double", "singleAccounting", "doubleAccounting"
    color="FF0000",      # Цвет (RGB в формате HEX)
    strike=False,        # Зачёркнутый
    shadow=False,        # Тень
)

# Частые варианты
bold_font = Font(bold=True)
red_font = Font(color="FF0000", bold=True)
big_font = Font(size=18)
```

### Подчёркивание

| Стиль | Описание |
|-------|----------|
| `"none"` | Без подчёркивания |
| `"single"` | Одинарное |
| `"double"` | Двойное |
| `"singleAccounting"` | Денежное одинарное |
| `"doubleAccounting"` | Денежное двойное |

## PatternFill — заливка

```python
from openpyxl.styles import PatternFill

# Типы заполнения
solid_fill = PatternFill(
    start_color="FFFF00",  # Цвет начала (RGB HEX)
    end_color="FFFF00",    # Цвет конца (для градиента тот же)
    fill_type="solid"      # Тип: "solid", "none", "gray0625", "gray125"
)

# Градиент
gradient_fill = PatternFill(
    start_color="4472C4",
    end_color="FFFFFF",
    fill_type="linear"     # Линейный градиент
)

# Частые цвета
white_fill = PatternFill(start_color="FFFFFF", fill_type="solid")
red_fill = PatternFill(start_color="FFC7CE", fill_type="solid")
green_fill = PatternFill(start_color="C6EFCE", fill_type="solid")
yellow_fill = PatternFill(start_color="FFEB9C", fill_type="solid")
blue_fill = PatternFill(start_color="4472C4", fill_type="solid")

# Без заливки
no_fill = PatternFill(fill_type="none")
```

## Side — стиль границы

```python
from openpyxl.styles import Side

# Все параметры
side = Side(
    style="thin",    # Стиль линии
    color="FF0000"   # Цвет границы
)

# Стиль линии
thin = Side(style="thin")           # Тонкая
medium = Side(style="medium")       # Средняя
thick = Side(style="thick")         # Толстая

# Пунктирные стили
dotted = Side(style="dotted")       # Пунктир
dashed = Side(style="dashed")       # Штрихпунктир

# Цвет границы
green_side = Side(style="thin", color="00B050")
red_side = Side(style="thick", color="FF0000")
```

## Border — границы ячейки

```python
from openpyxl.styles import Border, Side

# Все стороны
full_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
    diagonal=Side(style="thin"),     # Диагональная линия
    diagonal_direction=0,            # Направление диагонали
    verticalAlign=True,              # Выравнивание
    outline=True,                    # Внешняя граница
    start=Side(style="thin"),        # Начальная граница
    end=Side(style="thin"),          # Конечная граница
)

# Частые варианты
thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)

thick_border = Border(
    left=Side(style="thick"),
    right=Side(style="thick"),
    top=Side(style="thick"),
    bottom=Side(style="thick"),
)

bottom_border = Border(
    bottom=Side(style="medium")
)

no_border = Border()  # Без границ
```

## Alignment — выравнивание

```python
from openpyxl.styles import Alignment

# Все параметры
alignment = Alignment(
    horizontal="center",    # Горизонтальное: "general", "left", "center", "right", "fill", "justify", "centerContinuous", "distributed"
    vertical="center",      # Вертикальное: "top", "center", "bottom", "justify", "distributed"
    wrap_text=False,        # Перенос текста
    vertical_text=False,    # Вертикальный текст
    text_rotation=0,        # Поворот текста (0-180 или 255 = вертикальный)
    indent=0,               # Отступ (количество пробелов)
    relative_indent=0,      # Относительный отступ
)

# Частые варианты
center_align = Alignment(horizontal="center", vertical="center")
left_align = Alignment(horizontal="left")
wrap_align = Alignment(wrap_text=True)

# Поворот текста
rotation_45 = Alignment(text_rotation=45)
vertical_text = Alignment(text_rotation=255)

# Выравнивание по краю
left_top = Alignment(horizontal="left", vertical="top")
right_bottom = Alignment(horizontal="right", vertical="bottom")
```

## Числовые форматы

```python
# Стандартные форматы
cell.number_format = "0"           # Целое число
cell.number_format = "0.00"        # 2 знака после запятой
cell.number_format = "#,##0.00"    # Разделитель тысяч
cell.number_format = "0%"          # Процент
cell.number_format = "0.0%"        # Процент с десятичными
cell.number_format = "0.00E+00"    # Научный формат
cell.number_format = "0.00E-00"    # Научный формат (малые числа)

# Денежные форматы
cell.number_format = "\$#,##0.00" # Доллары
cell.number_format = "#,##0.00 ₽" # Рубли
cell.number_format = "[Blue]\$#,##0.00" # Цветной формат

# Даты
cell.number_format = "DD.MM.YYYY"       # 24.11.2025
cell.number_format = "YYYY-MM-DD"       # 2025-11-24
cell.number_format = "DD.MM.YYYY HH:MM" # 24.11.2025 14:30
cell.number_format = "DD.MM.YYYY HH:MM:SS" # 24.11.2025 14:30:45

# Текстовый формат
cell.number_format = "@"               # Текст
cell.number_format = "000-00-0000"     # Код с ведущими нулями
cell.number_format = "(0.00)"          # Отрицательные в скобках

# Пользовательские форматы
cell.number_format = "[Зеленый]+#,##0;[Красный]-#,##0" # Цвет по знаку
cell.number_format = "\"Год:\" 0"     # Текст + число
```

## Пример: полный отчёт с форматированием

```python
from openpyxl import Workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter
from datetime import datetime

wb = Workbook()
ws = wb.active
ws.title = "Отчёт"

# === Шрифты и цвета ===
header_font = Font(bold=True, size=12, color="FFFFFF")
title_font = Font(bold=True, size=16, color="1F4E79")
good_font = Font(color="00B050")
bad_font = Font(color="FF0000")

green_fill = PatternFill(start_color="C6EFCE", fill_type="solid")
red_fill = PatternFill(start_color="FFC7CE", fill_type="solid")
blue_fill = PatternFill(start_color="4472C4", fill_type="solid")
white_fill = PatternFill(start_color="FFFFFF", fill_type="solid")
thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)

center_align = Alignment(horizontal="center", vertical="center")

# === Заголовок ===
ws.merge_cells("A1:F1")
title_cell = ws["A1"]
title_cell.value = "Отчёт по продажам"
title_cell.font = title_font
title_cell.alignment = Alignment(horizontal="center")

# === Шапка таблицы ===
headers = ["Товар", "Количество", "Цена", "Сумма", "Статус", "Дата"]
for col_idx, header in enumerate(headers, 1):
    cell = ws.cell(row=2, column=col_idx, value=header)
    cell.font = header_font
    cell.fill = blue_fill
    cell.alignment = center_align
    cell.border = thin_border

# === Данные ===
products = [
    ("Ноутбук", 10, 45000),
    ("Мышь", 50, 1500),
    ("Клавиатура", 30, 3000),
    ("Монитор", 5, 25000),
    ("Кабель", 100, 300),
]

for row_idx, (name, qty, price) in enumerate(products, 3):
    total = qty * price

    # Статус
    if total >= 50000:
        status = "Высокий"
        status_fill = green_fill
        status_font = good_font
    elif total >= 10000:
        status = "Средний"
        status_fill = white_fill
        status_font = Font()
    else:
        status = "Низкий"
        status_fill = red_fill
        status_font = bad_font

    ws.append([name, qty, price, total, status, datetime.now()])

    # Форматирование строки
    for col in range(1, 7):
        cell = ws.cell(row=row_idx, column=col)
        cell.border = thin_border
        cell.alignment = center_align

    # Цвет статуса
    ws.cell(row=row_idx, column=5).fill = status_fill
    ws.cell(row=row_idx, column=5).font = status_font

    # Формат чисел
    ws.cell(row=row_idx, column=3).number_format = "#,##0"
    ws.cell(row=row_idx, column=4).number_format = "#,##0"
    ws.cell(row=row_idx, column=6).number_format = "DD.MM.YYYY HH:MM"

# === Настройка колонок ===
ws.column_dimensions["A"].width = 20
ws.column_dimensions["B"].width = 12
ws.column_dimensions["C"].width = 12
ws.column_dimensions["D"].width = 15
ws.column_dimensions["E"].width = 12
ws.column_dimensions["F"].width = 18

# Закрепить шапку
ws.freeze_panes = "A3"

wb.save("report.xlsx")
print("Отчёт создан!")
```

## Применение стилей к диапазонам

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

wb = Workbook()
ws = wb.active

# Данные
ws.append(["Имя", "Балл", "Статус"])
ws.append(["Алексей", 4.5, ""])
ws.append(["Мария", 3.0, ""])
ws.append(["Иван", 2.5, ""])

# Форматирование заголовков (диапазон A1:C1)
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

for cell in ws["A1:C1"]:
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center")

# Форматирование числового столбца (B2:B4)
for cell in ws["B2:B4"]:
    cell.number_format = "0.00"
    cell.alignment = Alignment(horizontal="center")

# Цветовая индикация статуса
for row in ws.iter_rows(min_row=2, max_row=4, min_col=2, max_col=2, values_only=False):
    cell = row[0]
    if cell.value >= 4.0:
        ws.cell(row=cell.row, column=3).value = "Отлично"
        ws.cell(row=cell.row, column=3).fill = PatternFill(start_color="C6EFCE", fill_type="solid")
    elif cell.value >= 3.0:
        ws.cell(row=cell.row, column=3).value = "Удовл."
    else:
        ws.cell(row=cell.row, column=3).value = "Неуд."
        ws.cell(row=cell.row, column=3).fill = PatternFill(start_color="FFC7CE", fill_type="solid")

wb.save("range_format.xlsx")
```

---

[← Операции с файлами](operations.md) | [Другие форматы →](other_formats.md)
