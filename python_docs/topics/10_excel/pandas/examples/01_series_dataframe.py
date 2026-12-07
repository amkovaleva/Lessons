"""Пример 01. Series и DataFrame: из чего состоит pandas.

Что показывает:
  - как создать Series и DataFrame;
  - индекс, столбцы, типы;
  - арифметику над столбцом целиком.

Запуск:
    python 01_series_dataframe.py
"""
import pandas as pd

# ---------------------------------------------------------------- Series
# Series = одномерный массив значений + подписи (индекс).
balls = pd.Series(
    [4.7, 3.9, 5.0],
    index=["Анна", "Борис", "Вера"],
    name="Балл",
)
print("Series:")
print(balls)
print()
print("Индекс:", list(balls.index))
print("Значения:", balls.to_list())
print("Среднее:", round(balls.mean(), 2))
print("Арифметика (умножили на 2):")
print(balls * 2)
print()

# ---------------------------------------------------------------- DataFrame
# DataFrame = несколько Series с общим индексом, то есть таблица.
students = pd.DataFrame({
    "Имя": ["Анна", "Борис", "Вера", "Глеб"],
    "Группа": ["ИТ-101", "ИТ-101", "ИТ-102", "ИТ-102"],
    "Возраст": [19, 20, 18, 21],
    "Балл": [4.7, 3.9, 5.0, 3.2],
})
print("DataFrame:")
print(students)
print()
print("shape (строки, столбцы):", students.shape)
print("columns:", list(students.columns))
print("dtypes:")
print(students.dtypes)
print()

# Столбец — это Series, поэтому к нему применимы те же методы.
print("Средний возраст:", students["Возраст"].mean())
print("Самый старший:", students["Возраст"].max())
print()

# Новый столбец создаётся присваиванием.
students["Балл_из_10"] = students["Балл"] * 2
print(students[["Имя", "Балл", "Балл_из_10"]])
print()

# DataFrame можно собрать и из списка словарей — по одному словарю на строку.
extra = pd.DataFrame([
    {"Имя": "Дарья", "Группа": "ИТ-101", "Возраст": 19, "Балл": 4.4},
    {"Имя": "Егор", "Группа": "ИТ-102", "Возраст": 20, "Балл": 4.1},
])
print("Из списка словарей:")
print(extra)
