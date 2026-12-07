"""Пример 08. Чистка данных: дубликаты, пробелы, типы, даты.

Что показывает:
  - чтение CSV с разделителем «;»;
  - duplicated / drop_duplicates;
  - strip и нормализацию регистра в строках;
  - astype и to_numeric с errors="coerce";
  - to_datetime и доступ к .dt;
  - переименование столбцов;
  - замену значений через replace.

Нужны файлы: data/students.xlsx, data/students_semicolon.csv
(там есть дубликат «  анна  »).

Запуск:
    python 08_cleaning.py
"""
import pandas as pd

from common import DATA

df = pd.read_excel(DATA / "students.xlsx", sheet_name="Студенты")
print("Исходные имена:", df["Имя"].tolist())
print()

# ---------------------------------------------------------------- CSV с «;»
# Русская локаль Excel часто сохраняет CSV с разделителем «;» и BOM.
# students_semicolon.csv — тот же students.csv, но с «;» вместо «,».
csv = pd.read_csv(DATA / "students_semicolon.csv", sep=";", encoding="utf-8-sig")
print("CSV с разделителем «;»:", csv.shape)
print(csv[["Имя", "Группа"]].head(3))
print()

# ---------------------------------------------------------------- дубликаты
print("Полных дубликатов строк:", df.duplicated().sum())
print()

# Дубликат по конкретному столбцу (после нормализации имен он проявится).
print("Дубликаты по имени (без учёта регистра):")
names = df["Имя"].str.strip().str.lower()
print("Повторяются:", names[names.duplicated()].tolist())
print()

# ---------------------------------------------------------------- строки
df["Имя"] = df["Имя"].str.strip()          # убрать пробелы по краям
df["Имя"] = df["Имя"].str.title()          # «анна» -> «Анна»
df["Город"] = df["Город"].str.strip().str.title()
print("После strip + title:", df["Имя"].tolist())
print()

# Длина строки, поиск подстроки, замена — всё через .str.
print("Длина имени:", df["Имя"].str.len().tolist())
print("Содержит 'а':", df["Имя"].str.contains("а").sum(), "строк")
print()

# Убираем дубликаты по имени, оставляя первую запись.
before = len(df)
df = df.drop_duplicates(subset=["Имя"], keep="first")
print(f"drop_duplicates: {before} -> {len(df)} строк")
print()

# ---------------------------------------------------------------- типы
# Сделаем «грязный» столбец, чтобы показать to_numeric.
df["Балл_текст"] = df["Балл"].astype(str)
df.loc[0, "Балл_текст"] = "4,7"      # запятая вместо точки
df.loc[1, "Балл_текст"] = "нет"       # текст вместо числа

print("Балл_текст:", df["Балл_текст"].head(3).tolist())
print("dtype:", df["Балл_текст"].dtype)
print()

# errors="coerce" превращает всё, что не число, в NaN — не падая с ошибкой.
converted = pd.to_numeric(df["Балл_текст"].str.replace(",", "."), errors="coerce")
print("После to_numeric:", converted.head(3).tolist())
print()

# astype меняет тип, но упадёт, если в столбце есть текст.
df["Возраст"] = df["Возраст"].astype("Int64")   # Int64 (с большой I) умеет хранить NaN
print("Возраст dtype:", df["Возраст"].dtype)
print()

# ---------------------------------------------------------------- даты
# to_datetime понимает большинство форматов.
df["Дата_зачисления"] = pd.to_datetime(df["Дата_зачисления"])
print("dtype даты:", df["Дата_зачисления"].dtype)
print()

# .dt даёт доступ к части даты.
df["Год"] = df["Дата_зачисления"].dt.year
df["Месяц"] = df["Дата_зачисления"].dt.month
df["День_недели"] = df["Дата_зачисления"].dt.day_name()
print(df[["Имя", "Дата_зачисления", "Год", "Месяц", "День_недели"]].head())
print()

# ---------------------------------------------------------------- имена столбцов
df = df.rename(columns={"Балл_текст": "Балл_сырой"})
df.columns = df.columns.str.strip().str.lower()
print("Столбцы после нормализации:", list(df.columns))
print()

# ---------------------------------------------------------------- replace
# Замена конкретных значений (например, опечаток в категориях).
df["группа"] = df["группа"].replace({"ИТ101": "ИТ-101", "ИТ 101": "ИТ-101"})
print(df["группа"].value_counts())
print()

print("Итоговая чистая таблица:")
print(df[["имя", "группа", "возраст", "балл"]])
