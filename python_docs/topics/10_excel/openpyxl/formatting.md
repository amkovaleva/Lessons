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

# Частые цвета
white_fill = PatternFill(start_color="FFFFFF", fill_type="solid")
red_fill = PatternFill(start_color="FFC7CE", fill_type="solid")
green_fill = PatternFill(start_color="C6EFCE", fill_type="solid")
yellow_fill = PatternFill(start_color="FFEB9C", fill_type="solid")
blue_fill = PatternFill(start_color="4472C4", fill_type="solid")

# Без заливки
no_fill = PatternFill(fill_type="none")
```

### Типы заливки PatternFill

| `fill_type` | Описание | Пример |
|-------------|----------|--------|
| `"solid"` | Сплошной цвет | Жёлтый фон |
| `"none"` | Без заливки | Прозрачный |
| `"gray0625"` | Сетка 6.25% | Серая сетка |
| `"gray125"` | Сетка 12.5% | Светлая сетка |

### Цвета в RGB HEX

Формат: `"RRGGBB"` — два символа на каждый канал (Red, Green, Blue), от `00` до `FF`.

```python
# Популярные цвета
"FFFFFF"  # Белый
"000000"  # Чёрный
"FF0000"  # Красный
"00FF00"  # Зелёный
"0000FF"  # Синий
"FFFF00"  # Жёлтый
"FFC7CE"  # Светло-красный (для ошибок)
"C6EFCE"  # Светло-зелёный (для успеха)
"4472C4"  # Синий (для заголовков)
```

---

## GradientFill — градиентная заливка

Градиенты позволяют плавно переходить от одного цвета к другому.

### Типы градиентов

| `type` | Описание |
|--------|----------|
| `"linear"` | Линейный градиент: цвета интерполируются вдоль области, по умолчанию слева направо; направление задаёт `degree` |
| `"path"` | Градиент от каждой границы области к её центру; `left`/`right`/`top`/`bottom` задают протяжённость заливки от соответствующей границы |

### Параметры GradientFill

| Параметр | Тип | Описание |
|----------|-----|----------|
| `type` | `str` | Тип градиента: `"linear"` или `"path"` |
| `degree` | `float` | Угол линейного градиента (0–360°) |
| `left` / `right` / `top` / `bottom` | `float` | Для `"path"`: доля заливки от соответствующей границы (0–1) |
| `stop` | `list[str]` | Цвета остановок (RGB HEX), например `["FFFFFF", "4472C4"]` |

> Цвета в `stop` располагаются равномерно. Если нужны точные позиции, передайте объекты `Stop(color, position)` из `openpyxl.styles.fills`, где `position` — от `0.0` до `1.0`.

### Примеры линейных градиентов

```python
from openpyxl import Workbook
from openpyxl.styles import GradientFill

wb = Workbook()
ws = wb.active

# 1. Простой линейный (слева направо): белый → синий
ws["A1"].value = "Градиент"
ws["A1"].fill = GradientFill(
    type="linear",
    stop=["FFFFFF", "4472C4"]
)

# 2. Линейный сверху вниз: красный → жёлтый
ws["A2"].fill = GradientFill(
    type="linear",
    degree=90,  # 0° = слева направо, 90° = сверху вниз
    stop=["FF0000", "FFFF00"]
)

# 3. Диагональный: синий → зелёный (угол 45°)
ws["A3"].fill = GradientFill(
    type="linear",
    degree=45,
    stop=["0000FF", "00FF00"]
)

# 4. С тремя цветами (градиент с остановками)
#    Красный → жёлтый → зелёный
ws["A4"].fill = GradientFill(
    type="linear",
    degree=0,
    stop=["FF0000", "FFFF00", "00FF00"]  # Цвета: начало, середина, конец
)

wb.save("gradient_linear.xlsx")
```

### Примеры path-градиентов

```python
from openpyxl import Workbook
from openpyxl.styles import GradientFill

wb = Workbook()
ws = wb.active

# 1. От краёв к центру: белый → синий
ws["B1"].fill = GradientFill(
    type="path",
    stop=["FFFFFF", "4472C4"]
)

# 2. Заливка от верхней границы на 20% высоты
ws["B2"].fill = GradientFill(
    type="path",
    top=0.2,
    stop=["FFFFFF", "FF0000"]
)

# 3. Заливка от левой и правой границ
ws["B3"].fill = GradientFill(
    type="path",
    left=0.1,
    right=0.1,
    stop=["FFFF00", "FF0000"]
)

wb.save("gradient_path.xlsx")
```

### Направление линейного градиента

| `degree` | Направление |
|-----------------|-------------|
| `0` | Слева → направо |
| `45` | Слева-сверху → Справа-снизу |
| `90` | Сверху → вниз |
| `135` | Справа-сверху → Слева-снизу |
| `180` | Справа → налево |
| `225` | Справа-снизу → Слева-сверху |
| `270` | Снизу → вверх |
| `315` | Слева-снизу → Справа-сверху |

### Применение градиента к диапазону

```python
from openpyxl import Workbook
from openpyxl.styles import GradientFill

wb = Workbook()
ws = wb.active

# Градиент на заголовок
ws.merge_cells("A1:D1")
ws["A1"].value = "Заголовок с градиентом"
ws["A1"].fill = GradientFill(
    type="linear",
    start="4472C4",
    end="FFFFFF",
    linear_degree=90  # Сверху вниз
)

# Градиент на ячейку с числом
ws["A2"].value = 42
ws["A2"].fill = GradientFill(
    type="linear",
    start="C6EFCE",  # Зелёный
    end="FFFFFF"
)

wb.save("gradient.xlsx")
```

---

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

Класс `Alignment` управляет расположением текста внутри ячейки: горизонтальное и вертикальное выравнивание, перенос строк, поворот текста.

```python
from openpyxl.styles import Alignment

# Все параметры
alignment = Alignment(
    horizontal="center",       # Горизонтальное выравнивание
    vertical="center",         # Вертикальное выравнивание
    wrap_text=False,           # Перенос длинного текста
    vertical_text=False,       # Вертикальный текст (режим)
    text_rotation=0,           # Поворот текста в градусах
    indent=0,                  # Отступ текста (в пробелах)
    relative_indent=0,         # Относительный отступ
    justify_line_distrib=False,# Выравнивание по ширине с распределением
    justify_cjk_line_align=True,# Выравнивание CJK
    text_rotation=0            # Поворот текста
)
```

### Горизонтальное выравнивание (`horizontal`)

| Значение | Описание | Пример использования |
|----------|----------|---------------------|
| `"general"` | Общий (по умолчанию, как вводится) | Обычный ввод |
| `"left"` | По левому краю | Текст слева |
| `"center"` | По центру | Заголовки |
| `"right"` | По правому краю | Числа, даты |
| `"fill"` | Заполнение (текст растягивается) | Длинный текст |
| `"justify"` | По ширине (justify) | Абзацы |
| `"centerContinuous"` | Непрерывный центр | Межстрочный |
| `"distributed"` | Распределение | Равномерное распределение |

### Вертикальное выравнивание (`vertical`)

| Значение | Описание | Пример использования |
|----------|----------|---------------------|
| `"top"` | По верхнему краю ячейки | Заголовки столбцов |
| `"center"` | По вертикальному центру | Таблицы |
| `"bottom"` | По нижнему краю ячейки | Подвалы |
| `"justify"` | По ширине с переносом | Многострочный текст |
| `"distributed"` | Распределение по высоте | Равномерное заполнение |

### Поворот текста (`text_rotation`)

| Значение | Описание | Визуально |
|----------|----------|-----------|
| `0` | Горизонтальный (по умолчанию) | Обычный текст |
| `1–90` | Поворот против часовой стрелки | ↗ под углом |
| `90` | Вертикально вверх | ↑ |
| `91–180` | Поворот против часовой (обратный) | ↖ |
| `180` | Перевернутый | ↕ перевёрнутый |
| `-1–-90` | Поворот по часовой стрелке | ↘ под углом |
| `-90` | Вертикально вниз | ↓ |
| `-91–-180` | Поворот по часовой (обратный) | ↙ |
| `255` | Вертикальный текст (столбцом) | Столбцом |

### Перенос текста (`wrap_text`)

| Значение | Описание |
|----------|----------|
| `False` | Текст в одну строку (обрезается) |
| `True` | Текст переносится на новую строку |

> При `wrap_text=True` нужно вручную увеличивать высоту строки (`ws.row_dimensions[row].height`) или включать автоматическую высоту.

### Отступ (`indent`)

| Значение | Описание |
|----------|----------|
| `0` | Без отступа |
| `1+` | Отступ в пробелах (1 = один пробел) |

### Примеры выравнивания

```python
from openpyxl.styles import Alignment

# 1. Центр по горизонтали и вертикали
center = Alignment(horizontal="center", vertical="center")

# 2. Левый верхний угол
top_left = Alignment(horizontal="left", vertical="top")

# 3. Правый нижний угол
bottom_right = Alignment(horizontal="right", vertical="bottom")

# 4. Верхний центр (для заголовков столбцов)
top_center = Alignment(horizontal="center", vertical="top")

# 5. Нижний центр (для подвалов)
bottom_center = Alignment(horizontal="center", vertical="bottom")

# 6. Левый край с переносом текста
wrap_left = Alignment(horizontal="left", vertical="top", wrap_text=True)

# 7. Центр с переносом текста
wrap_center = Alignment(horizontal="center", vertical="center", wrap_text=True)

# 8. Поворот на 45 градусов
diagonal = Alignment(text_rotation=45)

# 9. Поворот на -90 (вертикально вниз)
vertical_down = Alignment(text_rotation=-90)

# 10. Вертикальный текст столбцом (CJK)
vertical_cjk = Alignment(vertical_text=True)

# 11. Перенос текста + центр + отступ
wrap_center_indent = Alignment(
    horizontal="center",
    vertical="center",
    wrap_text=True,
    indent=1
)
```

### Вертикальный текст — подробный разбор

#### Способ 1: Поворот на 90° или -90°

```python
from openpyxl import Workbook
from openpyxl.styles import Alignment

wb = Workbook()
ws = wb.active

# Текст идёт вверх (-90°)
ws["A1"].value = "Вертикальный текст"
ws["A1"].alignment = Alignment(text_rotation=-90)

# Текст идёт вверх (90°)
ws["A2"].value = "Так тоже вертикально"
ws["A2"].alignment = Alignment(text_rotation=90)

# Текст под углом 45°
ws["A3"].value = "Диагональный"
ws["A3"].alignment = Alignment(text_rotation=45)

wb.save("vertical_text.xlsx")
```

#### Способ 2: Вертикальный режим (vertical_text)

```python
# Для восточноазиатских шрифтов — каждая буква на новой строке
ws["B1"].value = "Вертикальный"
ws["B1"].alignment = Alignment(vertical_text=True)
```

#### Способ 3: Посимвольный перенос (ручной)

```python
# Каждый символ на новой строке через \n
text = "\n".join("Посимвольный перенос")
ws["C1"].value = text
ws["C1"].alignment = Alignment(wrap_text=True, vertical="top")
ws.row_dimensions[1].height = 120  # Увеличить высоту строки
```

### Выравнивание по верху и центру

```python
from openpyxl import Workbook
from openpyxl.styles import Alignment

wb = Workbook()
ws = wb.active

# Заголовки столбцов — верхний центр
top_center_align = Alignment(horizontal="center", vertical="top")

headers = ["Имя", "Фамилия", "Балл"]
for col, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=header)
    cell.alignment = top_center_align

# Данные — центр по вертикали
center_align = Alignment(horizontal="center", vertical="center")

for row in range(2, 5):
    for col in range(1, 4):
        cell = ws.cell(row=row, column=col)
        cell.alignment = center_align

# Данные — нижний центр
bottom_center_align = Alignment(horizontal="center", vertical="bottom")

# Перенос текста + верхний центр
wrap_top_center = Alignment(horizontal="center", vertical="top", wrap_text=True)
ws["D1"].value = "Длинный заголовок\nв две строки"
ws["D1"].alignment = wrap_top_center

wb.save("alignment.xlsx")
```

### Полный пример: таблица с разными выравниваниями

```python
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side

wb = Workbook()
ws = wb.active

thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

# Заголовок — верхний центр
top_center = Alignment(horizontal="center", vertical="top")
ws.append(["Имя", "Возраст", "Город", "Примечание"])
for cell in ws[1]:
    cell.font = Font(bold=True)
    cell.alignment = top_center
    cell.border = thin_border

# Данные — центр по вертикали
center_v = Alignment(horizontal="center", vertical="center")
# Данные — левый верхний
top_left = Alignment(horizontal="left", vertical="top")
# Данные — правый верхний (для чисел)
top_right = Alignment(horizontal="right", vertical="top")

rows = [
    ("Алексей", 25, "Москва", "Студент"),
    ("Мария", 30, "Санкт-Петербург", "Инженер"),
    ("Иван", 22, "Казань", "Длинное примечание с подробной информацией о студенте"),
]

for row_idx, (name, age, city, note) in enumerate(rows, 2):
    ws.cell(row=row_idx, column=1, value=name).alignment = top_left
    ws.cell(row=row_idx, column=2, value=age).alignment = top_right
    ws.cell(row=row_idx, column=3, value=city).alignment = top_left
    ws.cell(row=row_idx, column=4, value=note).alignment = top_left

    # Перенос длинного текста
    if len(note) > 20:
        ws.cell(row=row_idx, column=4).alignment = Alignment(
            horizontal="left", vertical="top", wrap_text=True
        )
        ws.row_dimensions[row_idx].height = 40  # Авто-высота

wb.save("full_alignment.xlsx")
```

### Все параметры Alignment — итоговая таблица

| Параметр | Тип | По умолчанию | Описание |
|----------|-----|--------------|----------|
| `horizontal` | `str` | `"general"` | Горизонтальное выравнивание (см. таблицу выше) |
| `vertical` | `str` | `"bottom"` | Вертикальное выравнивание (см. таблицу выше) |
| `text_rotation` | `int` | `0` | Поворот текста: -90..90, 180, 255 |
| `wrap_text` | `bool` | `False` | Перенос длинного текста |
| `vertical_text` | `bool` | `False` | Вертикальный режим (CJK) |
| `indent` | `int` | `0` | Отступ в пробелах |
| `relative_indent` | `int` | `0` | Относительный отступ |
| `justify_line_distrib` | `bool` | `False` | Выравнивание с распределением |
| `justify_cjk_line_align` | `bool` | `True` | Выравнивание CJK строк |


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
cell.number_format = "dd.mm.yyyy"       # 24.11.2025
cell.number_format = "yyyy-mm-dd"       # 2025-11-24
cell.number_format = "dd.mm.yyyy hh:mm" # 24.11.2025 14:30
cell.number_format = "dd.mm.yyyy hh:mm:ss" # 24.11.2025 14:30:45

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
    ws.cell(row=row_idx, column=6).number_format = "dd.mm.yyyy hh:mm"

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
