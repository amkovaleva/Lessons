"""Пример 11. Сводные таблицы и кросстабы.

Что показывает:
  - pivot_table: строки, столбцы, значения, aggfunc;
  - несколько агрегаций и margins;
  - fill_value;
  - crosstab для частот;
  - melt / stack / unstack — смена формы таблицы;
  - pivot без агрегации (когда комбинации уникальны).

Нужны файлы: data/sales.xlsx (листы «Заказы», «Товары»),
data/students.xlsx (лист «Оценки»).

Запуск:
    python 11_pivot.py
"""
import pandas as pd

from common import DATA

orders = pd.read_excel(DATA / "sales.xlsx", sheet_name="Заказы")
orders["Сумма"] = orders["Количество"] * orders["Цена"] * (1 - orders["Скидка"])

# ---------------------------------------------------------------- базовая сводная
# Строки — города, столбцы — категории, значения — сумма выручки.
pivot = pd.pivot_table(
    orders,
    values="Сумма",
    index="Город",
    columns="Категория",
    aggfunc="sum",
)
print("Выручка: города × категории")
print(pivot.round(0))
print()

# Пустые комбинации можно заменить нулями.
pivot0 = pd.pivot_table(
    orders,
    values="Сумма",
    index="Город",
    columns="Категория",
    aggfunc="sum",
    fill_value=0,
)
print("То же с fill_value=0:")
print(pivot0.round(0))
print()

# margins=True добавляет итоги по строкам и столбцам.
with_margins = pd.pivot_table(
    orders,
    values="Сумма",
    index="Город",
    columns="Категория",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Итого",
)
print("С итогами:")
print(with_margins.round(0))
print()

# ---------------------------------------------------------------- другая агрегация
print("Средний чек: города × категории")
print(
    pd.pivot_table(
        orders,
        values="Сумма",
        index="Город",
        columns="Категория",
        aggfunc="mean",
        fill_value=0,
    ).round(0)
)
print()

# Несколько агрегаций сразу — колонки станут многоуровневыми.
print("Сумма и количество заказов одновременно:")
print(
    pd.pivot_table(
        orders,
        values="Сумма",
        index="Город",
        columns="Категория",
        aggfunc=["sum", "count"],
        fill_value=0,
    ).round(0)
)
print()

# ---------------------------------------------------------------- crosstab
# Кросстаб считает частоты: сколько заказов в каждой паре (город, категория).
print("crosstab — количество заказов:")
print(pd.crosstab(orders["Город"], orders["Категория"]))
print()

# normalize="index" — доли внутри строки.
print("crosstab — доли внутри города:")
print(pd.crosstab(orders["Город"], orders["Категория"], normalize="index").round(2))
print()

# values + aggfunc — уже не частоты, а сумма.
print("crosstab — сумма выручки:")
print(
    pd.crosstab(
        orders["Город"],
        orders["Категория"],
        values=orders["Сумма"],
        aggfunc="sum",
        margins=True,
    ).round(0)
)
print()

# ---------------------------------------------------------------- pivot по оценкам
# Второй лист students.xlsx — «Оценки» в длинном формате.
marks = pd.read_excel(DATA / "students.xlsx", sheet_name="Оценки")
print("Лист «Оценки» — длинный формат:")
print(marks.head())
print()

marks_pivot = pd.pivot_table(
    marks,
    values="Оценка",
    index="Имя",
    columns="Предмет",
    aggfunc="mean",
)
print("Оценки: студенты × предметы:")
print(marks_pivot)
print()

# Средний балл по предмету — сводная «в другую сторону».
print("Средний балл по предметам:")
print(marks_pivot.mean().round(2))
print()

# ---------------------------------------------------------------- melt / stack
# melt превращает «широкую» таблицу в «длинную» — обратная операция к pivot.
wide = pd.DataFrame({
    "Студент": ["Анна", "Борис"],
    "Математика": [5, 3],
    "Python": [4, 4],
    "Физика": [5, 3],
})
print("Широкая таблица:")
print(wide)
print()

long = wide.melt(
    id_vars="Студент",
    var_name="Предмет",
    value_name="Оценка",
)
print("melt -> длинная таблица:")
print(long)
print()

print("Средний балл по предметам после melt:")
print(long.groupby("Предмет")["Оценка"].mean().round(2))
print()

# stack/unstack — то же самое через MultiIndex.
stacked = wide.set_index("Студент").stack()
print("stack:")
print(stacked.head(6))
print()

print("unstack возвращает широкий вид:")
print(stacked.unstack().head(2))
print()

# ---------------------------------------------------------------- pivot
# pivot не агрегирует: комбинации индекс+столбец должны быть уникальны.
small = orders[["Клиент", "Категория", "Сумма"]].head(6)
print("pivot без агрегации (данные уникальны):")
print(small.pivot(index="Клиент", columns="Категория", values="Сумма"))
