# pandas

Библиотека **pandas** — мощный инструмент для анализа данных.

```bash
pip install pandas openpyxl
```

## Документация

Официальная документация: [pandas.pydata.org/docs](https://pandas.pydata.org/docs/)

## Установка

```bash
pip install pandas openpyxl
```

> `openpyxl` нужен pandas для чтения/записи `.xlsx` файлов.

## Возможности

- Быстрое чтение/запись Excel
- Анализ и фильтрация данных
- Группировки и сводные таблицы
- Визуализация (через matplotlib)
- Обработка пропущенных значений

---

## Чтение файлов

### Чтение .xlsx

```python
import pandas as pd

# Чтение всего листа
df = pd.read_excel("data.xlsx", sheet_name="Лист1")

# Чтение конкретного листа по индексу
df = pd.read_excel("data.xlsx", sheet_name=0)

# Чтение нескольких листов
dfs = pd.read_excel("data.xlsx", sheet_name=["Лист1", "Лист2"])

# Чтение всех листов
dfs = pd.read_excel("data.xlsx", sheet_name=None)

# Чтение конкретных столбцов
df = pd.read_excel("data.xlsx", usecols=["Имя", "Возраст"])

# Пропуск строк
df = pd.read_excel("data.xlsx", skiprows=1)

# Отображение
print(df.head())   # Первые 5 строк
print(df.info())   # Описание структуры
```

### Чтение .xls

```python
import pandas as pd

# pandas поддерживает .xls (нужен xlrd)
df = pd.read_excel("old_file.xls", sheet_name="Лист1")

print(df.head())
```

> Для `.xls` нужен установленный `xlrd>=1.0.0`.

### Чтение .csv

```python
import pandas as pd

# Базовое чтение
df = pd.read_csv("data.csv")

# С кодировкой
df = pd.read_csv("data.csv", encoding="utf-8")

# С разделителем (табуляция)
df = pd.read_csv("data.tsv", sep="\t")

# Пропуск строк
df = pd.read_csv("data.csv", skiprows=2)

# Конкретные столбцы
df = pd.read_csv("data.csv", usecols=["Имя", "Возраст"])

# Отображение
print(df.head())
print(df.shape)  # (строки, столбцы)
```

---

## Запись файлов

### Запись .xlsx

```python
import pandas as pd

data = {
    "Имя": ["Алексей", "Мария", "Иван"],
    "Оценка": [4, 5, 3],
    "Группа": ["ИТ-101", "ИТ-101", "ИТ-102"],
}
df = pd.DataFrame(data)

# Запись на один лист
df.to_excel("output.xlsx", index=False, sheet_name="Оценки")

# Запись на несколько листов
with pd.ExcelWriter("multi_sheet.xlsx") as writer:
    df1.to_excel(writer, sheet_name="Студенты", index=False)
    df2.to_excel(writer, sheet_name="Группы", index=False)
```

### Запись .xls

```python
import pandas as pd

df = pd.DataFrame({"A": [1, 2, 3], "B": [4, 5, 6]})

# pandas поддерживает запись в .xls (нужен xlwt)
df.to_excel("output.xls", index=False)
```

> Для `.xls` нужен установленный `xlwt`.

### Запись .csv

```python
import pandas as pd

df = pd.DataFrame({
    "Имя": ["Алексей", "Мария", "Иван"],
    "Возраст": [25, 30, 28],
})

# Базовая запись
df.to_csv("output.csv", index=False)

# С кодировкой
df.to_csv("output.csv", index=False, encoding="utf-8-sig")

# С разделителем (табуляция)
df.to_csv("output.tsv", index=False, sep="\t")
```

> `utf-8-sig` — кодировка для корректного отображения кириллицы в Excel.

---

## Изменение файлов

### Изменение .xlsx

```python
import pandas as pd

# Чтение
df = pd.read_excel("students.xlsx")

# Изменение: добавить столбец
df["Статус"] = df["Балл"].apply(
    lambda x: "Отлично" if x >= 4.0 else "Нужно улучшить"
)

# Изменение: изменить значение
df.loc[df["Имя"] == "Алексей", "Балл"] = 5.0

# Удаление столбца
df.drop("Возраст", axis=1, inplace=True)

# Фильтрация и сохранение
excellent = df[df["Балл"] >= 4.0]
excellent.to_excel("excellent.xlsx", index=False)

# Перезапись
df.to_excel("students.xlsx", index=False)
```

### Изменение .csv

```python
import pandas as pd

# Чтение
df = pd.read_csv("data.csv", encoding="utf-8")

# Изменение
df["Новый_столбец"] = df["Столбец_A"] * 2
df = df[df["Столбец_A"] > 10]  # Фильтрация

# Перезапись
df.to_csv("data.csv", index=False, encoding="utf-8-sig")
```

### Изменение .xls

```python
import pandas as pd

# Чтение
df = pd.read_excel("old.xls")

# Изменение
df["Результат"] = df["Оценка"] * 10

# Сохранение
df.to_excel("modified.xls", index=False)
```

---

## Анализ данных

```python
import pandas as pd

df = pd.read_excel("students.xlsx")

# Статистика
print(df["Балл"].describe())

# Фильтрация
excellent = df[df["Балл"] >= 4.0]

# Группировка
group_avg = df.groupby("Группа")["Балл"].mean()

# Сортировка
sorted_df = df.sort_values("Балл", ascending=False)

# Сводная таблица
pivot = pd.pivot_table(
    df,
    values="Балл",
    index="Группа",
    columns="Предмет",
    aggfunc="mean"
)

# Обработка пропусков
df.dropna()       # Удалить пропуски
df.fillna(0)      # Заполнить нулями
```

---

## Сравнение форматов

| Формат | Чтение | Запись | Поддержка |
|--------|--------|--------|-----------|
| `.xlsx` | ✅ `pd.read_excel()` | ✅ `df.to_excel()` | openpyxl |
| `.xls` | ✅ `pd.read_excel()` | ✅ `df.to_excel()` | xlrd + xlwt |
| `.csv` | ✅ `pd.read_csv()` | ✅ `df.to_csv()` | Встроенный |

---

## Когда использовать pandas

- Анализ больших наборов данных
- Сводные таблицы и группировки
- Фильтрация и трансформация данных
- Визуализация и статистика

---

[← Другие форматы](openpyxl/other_formats.md) | [Упражнения →](exercises.md)
