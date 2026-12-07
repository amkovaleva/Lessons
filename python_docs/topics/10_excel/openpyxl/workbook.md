# Workbook

Класс `Workbook` представляет собой книгу Excel.

## Создание книги

```python
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Студенты"

wb.save("new_file.xlsx")
```

## Свойства Workbook

| Свойство | Тип | Описание |
|----------|-----|----------|
| `wb.sheetnames` | `list[str]` | Имена всех листов |
| `wb.worksheets` | `list[Worksheet]` | Все листы в порядке |
| `wb.active` | `Worksheet` | Активный лист |
| `wb.properties` | `WorkbookProperties` | Метаданные (автор, дата) |
| `wb.read_only` | `bool` | Режим только чтения |
| `wb.write_only` | `bool` | Режим только записи |

## Методы Workbook

| Метод | Описание |
|-------|----------|
| `wb[имя]` | Получить лист по имени |
| `wb.create_sheet(name, index)` | Создать новый лист |
| `wb.copy_worksheet(ws)` | Копировать лист |
| `wb.remove(ws)` / `del wb[имя]` | Удалить лист |
| `wb.save(filename)` | Сохранить книгу |
| `wb.close()` | Закрыть книгу (освободить память) |

## Примеры использования

```python
from openpyxl import load_workbook

wb = load_workbook("data.xlsx")

# Свойства
print(wb.sheetnames)          # ['Студенты', 'Группы']
print(wb.active)              # <Worksheet "Студенты">
print(wb.worksheets)          # [<Worksheet ...>, <Worksheet ...>]

# Доступ к листам
ws1 = wb["Студенты"]          # По имени
ws2 = wb.worksheets[0]        # По индексу
ws3 = wb.active               # Активный

# Создание листа
ws = wb.create_sheet("Отчёт")
ws = wb.create_sheet("Данные", 0)  # В начало

# Копирование
ws_copy = wb.copy_worksheet(wb["Студенты"])
ws_copy.title = "Копия"

# Удаление
del wb["Удалённый"]
# или
wb.remove(wb["Удалённый"])

# Сохранение и закрытие
wb.save("data.xlsx")
wb.close()
```

## Управление листами

### Список листов

```python
wb = load_workbook("data.xlsx")

# Все имена листов
print(wb.sheetnames)
# ['Студенты', 'Группы', 'Расписание']

# Тип данных — список строк
print(type(wb.sheetnames))  # <class 'list'>
```

### Переключение между листами

```python
wb = load_workbook("data.xlsx")

# Получить активный лист
ws = wb.active
print(ws.title)  # Имя активного листа

# Переключение по имени
ws = wb["Группы"]

# Переключение по индексу
ws = wb.worksheets[0]  # Первый лист
ws = wb.worksheets[-1] # Последний лист

# Получить все листы
for sheet in wb.worksheets:
    print(sheet.title)
```

### Создание и удаление листов

```python
wb = load_workbook("data.xlsx")

# Создание нового листа
ws = wb.create_sheet("Отчёт")

# Создание в определённом месте
ws = wb.create_sheet("Данные", 0)  # В начало

# Удаление листа
del wb["Удалённый лист"]

# Или
wb.remove(wb["Удалённый лист"])

# Сохранение
wb.save("data.xlsx")
```

### Копирование листа

```python
wb = load_workbook("data.xlsx")

# Копирование внутри книги
source = wb["Студенты"]
target = wb.copy_worksheet(source)
target.title = "Студенты (копия)"

wb.save("data.xlsx")
```

## Метаданные (WorkbookProperties)

```python
from openpyxl import load_workbook
from datetime import datetime

wb = load_workbook("data.xlsx")
props = wb.properties

# Чтение
print(props.title)            # Название документа
print(props.creator)          # Автор
print(props.description)      # Описание
print(props.created)          # Дата создания

# Запись
props.title = "Отчёт Q4"
props.creator = "Иванов А.С."
props.description = "Ежеквартальный отчёт"
props.created = datetime.now()

wb.save("data.xlsx")
```

---

[← openpyxl](index.md) | [Worksheet →](worksheet.md)
