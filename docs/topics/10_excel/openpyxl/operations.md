# Операции с Excel-файлами

## Чтение файлов

### load_workbook — аргументы

```python
from openpyxl import load_workbook

wb = load_workbook(
    filename="data.xlsx",     # путь к файлу (str или Path)
    read_only=False,          # True = режим только чтения (быстрее для больших файлов)
    write_only=False,         # True = режим записи (для генерации больших файлов)
    data_only=False,          # False = читать формулы, True = читать результаты формул
    keep_vba=False,           # True = сохранить VBA-макросы
    keep_links=True,          # True = сохранить внешние ссылки
    rich_text_tags=True,      # True = обрабатывать теги rich text
)
```

| Аргумент | Тип | По умолчанию | Описание |
|----------|-----|--------------|----------|
| `filename` | `str` / `Path` | — | Путь к файлу (обязательный) |
| `read_only` | `bool` | `False` | `True` — режим только чтения (быстрее, меньше памяти) |
| `write_only` | `bool` | `False` | `True` — режим записи (для больших файлов) |
| `data_only` | `bool` | `False` | `True` — читать результаты формул вместо формул |
| `keep_vba` | `bool` | `False` | `True` — сохранить VBA-макросы |
| `keep_links` | `bool` | `True` | `True` — сохранить внешние ссылки |
| `rich_text_tags` | `bool` | `True` | `True` — обрабатывать теги rich text |

### Примеры использования

```python
from openpyxl import load_workbook

# Базовое открытие
wb = load_workbook("data.xlsx")

# Только чтение (быстрее для больших файлов)
wb = load_workbook("large_file.xlsx", read_only=True)

# Читать результаты формул
wb = load_workbook("report.xlsx", data_only=True)

# С Path
from pathlib import Path
wb = load_workbook(Path("docs") / "data.xlsx")

# Сохранение макросов
wb = load_workbook("macros.xlsx", keep_vba=True)
```

### Чтение данных

```python
wb = load_workbook("data.xlsx")
ws = wb.active

# Чтение значения ячейки
print(ws["A1"].value)
print(ws.cell(row=1, column=2).value)

# Перебор строк
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)

# Перебор столбцов
for col in ws.iter_cols(min_row=1, max_col=3, values_only=True):
    print(col)

# Все листы
for sheet in wb.worksheets:
    print(f"Лист: {sheet.title}, строк: {sheet.max_row}")
```

---

## Запись файлов

### Создание и запись

```python
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Студенты"

# Заголовки
ws.append(["Имя", "Фамилия", "Балл"])

# Данные
students = [
    ["Алексей", "Иванов", 4.5],
    ["Мария", "Петрова", 4.8],
    ["Иван", "Сидоров", 3.9],
]

for student in students:
    ws.append(student)

# Сохранение
wb.save("students.xlsx")
```

### Несколько листов

```python
wb = Workbook()

# Первый лист
ws1 = wb.active
ws1.title = "Студенты"
ws1.append(["Имя", "Балл"])
ws1.append(["Алексей", 4.5])

# Второй лист
ws2 = wb.create_sheet("Группы")
ws2.append(["Группа", "Студентов"])
ws2.append(["ИТ-101", 25])
ws2.append(["ИТ-102", 30])

wb.save("multiple_sheets.xlsx")
```

---

## Изменение файлов

### Изменение существующего файла

```python
from openpyxl import load_workbook

# Открываем существующий файл
wb = load_workbook("students.xlsx")
ws = wb.active

# Изменение ячейки
ws["B2"] = 5.0  # Обновить оценку

# Добавление строки
ws.append(["Новый", "Студент", 4.0])

# Вставка формулы
ws["D2"] = "=C2*10"  # Формула Excel

# Удаление строки
ws.delete_rows(1)  # Удалить первую строку

# Удаление столбца
ws.delete_cols(3)  # Удалить третий столбец

wb.save("students.xlsx")
```

---

[← Cell](cell.md) | [Форматирование →](formatting.md)
