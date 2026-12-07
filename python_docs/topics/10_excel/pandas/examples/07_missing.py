"""Пример 07. Пропуски: поиск, удаление, заполнение.

Что показывает:
  - isna / notna / isna().sum();
  - dropna с subset и how;
  - fillna числом, средним, медианой, «вперёд/назад»;
  - заполнение средним по группе через groupby + transform;
  - интерполяцию;
  - чем опасен dropna без аргументов.

Нужен файл: data/students.xlsx (в нём специально есть пропуски).

Запуск:
    python 07_missing.py
"""
import pandas as pd

from common import DATA

df = pd.read_excel(DATA / "students.xlsx", sheet_name="Студенты")
print("Исходные данные:")
print(df[["Имя", "Возраст", "Балл"]])
print()

# ---------------------------------------------------------------- поиск
print("Есть ли пропуски вообще:", df.isna().any().any())
print()
print("Сколько пропусков в каждом столбце:")
print(df.isna().sum())
print()

print("Доля пропусков:")
print((df.isna().mean() * 100).round(1).astype(str) + " %")
print()

print("Строки с пропуском хотя бы где-то:")
print(df.loc[df.isna().any(axis=1), ["Имя", "Возраст", "Балл"]])
print()

# ---------------------------------------------------------------- dropna
print("dropna() без аргументов удаляет строку при любом пропуске:")
print("Было строк:", len(df), "-> осталось:", len(df.dropna()))
print()

print("dropna(subset=['Балл']) удаляет только строки без балла:")
print(df.dropna(subset=["Балл"])[["Имя", "Возраст", "Балл"]])
print()

print("dropna(how='all') удаляет только полностью пустые строки:")
print("Осталось:", len(df.dropna(how="all")))
print()

# ---------------------------------------------------------------- fillna
filled = df.copy()
filled["Возраст"] = filled["Возраст"].fillna(filled["Возраст"].median())
filled["Балл"] = filled["Балл"].fillna(filled["Балл"].mean())
print("Заполнили возраст медианой, балл средним:")
print(filled[["Имя", "Возраст", "Балл"]])
print()

# Заполнить конкретным значением.
print("Балл = 0 там, где пусто:")
print(df["Балл"].fillna(0).tolist())
print()

# Заполнить предыдущим/следующим значением — полезно для временных рядов.
series = pd.Series([10, None, None, 40, None])
print("Исходный ряд:      ", series.tolist())
print("ffill (вперёд):     ", series.ffill().tolist())
print("bfill (назад):      ", series.bfill().tolist())
print("interpolate:        ", series.interpolate().tolist())
print()

# ---------------------------------------------------------------- заполнение по группам
# Иногда среднее по всей таблице — плохая замена: лучше среднее по группе.
filled2 = df.copy()
filled2["Балл"] = filled2["Балл"].fillna(
    filled2.groupby("Группа")["Балл"].transform("mean")
)
print("Балл заполнен средним по своей группе:")
print(filled2[["Имя", "Группа", "Балл"]].head(9).round(2))
print()

# Проверка, что пропусков не осталось.
print("Осталось пропусков в балле:", int(filled2["Балл"].isna().sum()))
print()

# ---------------------------------------------------------------- сравнение
print("Итоговая таблица без пропусков в балле:")
clean = df.dropna(subset=["Балл"]).copy()
clean["Балл"] = clean["Балл"].round(1)
print(clean[["Имя", "Группа", "Балл"]])
print()

# Сколько строк потеряли при разных стратегиях.
print("Стратегия            строк осталось")
print("как есть            ", len(df))
print("dropna()            ", len(df.dropna()))
print("dropna(subset=Балл) ", len(df.dropna(subset=["Балл"])))
