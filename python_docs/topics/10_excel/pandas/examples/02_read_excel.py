"""Пример 02. Чтение Excel и CSV, первый осмотр данных.

Что показывает:
  - read_excel: один лист, все листы, конкретные столбцы;
  - read_csv: разделитель, кодировка, parse_dates, skiprows, na_values;
  - head / tail / sample / info / describe;
  - как быстро понять, что лежит в таблице.

Нужны файлы: data/students.xlsx, data/orders.csv, data/products.csv,
data/students_semicolon.csv (создаются автоматически из CSV-источников в data/).

Запуск:
    python 02_read_excel.py
"""
import io

import pandas as pd

from common import DATA

# ---------------------------------------------------------------- чтение
# sheet_name можно задать именем, номером или None (тогда вернётся словарь листов).
students = pd.read_excel(DATA / "students.xlsx", sheet_name="Студенты")
print("Лист «Студенты»:")
print(students)
print()

# Все листы сразу — словарь {имя_листа: DataFrame}.
sheets = pd.read_excel(DATA / "students.xlsx", sheet_name=None)
print("Листы в файле:", list(sheets))
print()

# Только нужные столбцы — экономим память на больших файлах.
short = pd.read_excel(
    DATA / "students.xlsx",
    sheet_name="Студенты",
    usecols=["Имя", "Балл"],
)
print("Только имя и балл:")
print(short.head(3))
print()

# ---------------------------------------------------------------- осмотр
print("Первые 3 строки:")
print(students.head(3))
print()

print("Последние 2 строки:")
print(students.tail(2))
print()

print("Случайная строка (полезно для проверки данных):")
print(students.sample(1))
print()

print("shape:", students.shape)
print("columns:", list(students.columns))
print()

# info() показывает типы и количество непустых значений — сразу видно пропуски.
print("info():")
students.info()
print()

# describe() считает статистику по числовым столбцам.
print("describe() по баллам:")
print(students["Балл"].describe())
print()

# У категориального столбца статистика другая: частота и число уникальных.
print("describe() по городу:")
print(students["Город"].describe())
print()

# ---------------------------------------------------------------- CSV
# Обычный CSV: разделитель «,», кодировка utf-8-sig (BOM от Excel).
orders = pd.read_csv(DATA / "orders.csv", encoding="utf-8-sig")
print("CSV с запятой:", orders.shape)
print(orders.head(3))
print()

# pandas сам распознаёт даты, если попросить.
orders = pd.read_csv(
    DATA / "orders.csv",
    encoding="utf-8-sig",
    parse_dates=["Дата"],
)
print("Дата стала datetime:", orders["Дата"].dtype)
print()

# ---------------------------------------------------------------- skiprows/names
# Бывает, что нужные данные начинаются не с первой строки файла.
# Здесь специально пропускаем строку заголовка и задаём имена сами.
with_title = pd.read_csv(
    DATA / "products.csv",
    encoding="utf-8-sig",
    skiprows=1,
    names=["Категория", "Ставка_НДС", "Поставщик"],
)
print("skiprows + names:")
print(with_title)
print()

# Разделитель «;» встречается в файлах, сохранённых русской локалью Excel.
semicolon = pd.read_csv(
    DATA / "students_semicolon.csv",
    sep=";",
    encoding="utf-8-sig",
)
print("CSV с разделителем «;» — без sep= прочитался бы одной колонкой:")
print("shape:", semicolon.shape)
print(semicolon[["Имя", "Балл"]].head(3))
print()

# na_values задаёт, какие значения считать пропусками.
print("na_values=['нет'] — «нет» станет NaN:")
demo = pd.read_csv(
    io.StringIO("Балл\n4.5\nнет\n3.9\n"),
    na_values=["нет"],
)
print(demo)
print("Пропусков:", int(demo["Балл"].isna().sum()))
