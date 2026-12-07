"""Пример 15. Мини-отчёт: все приёмы вместе.

Задача: по файлу data/sales.xlsx построить отчёт для руководителя.

Что показывает:
  - цепочку обработки от чтения до сохранения;
  - join справочника, вычисление выручки, группировки, сводную таблицу;
  - топ клиентов, динамику по месяцам, долю категорий;
  - запись готового отчёта в Excel на несколько листов.

Запуск:
    python 15_report.py
"""
import pandas as pd

from common import DATA, OUT

# ---------------------------------------------------------------- 1. загрузка
orders = pd.read_excel(DATA / "sales.xlsx", sheet_name="Заказы")
products = pd.read_excel(DATA / "sales.xlsx", sheet_name="Товары")
print(f"Загружено заказов: {len(orders)}")
print(f"Период: {orders['Дата'].min().date()} — {orders['Дата'].max().date()}")
print()

# ---------------------------------------------------------------- 2. подготовка
# Выручка с учётом скидки.
orders["Сумма"] = orders["Количество"] * orders["Цена"] * (1 - orders["Скидка"])

# Присоединяем поставщика из справочника.
df = orders.merge(products[["Категория", "Поставщик"]], on="Категория", how="left")

# Месяц — для динамики.
df["Месяц"] = df["Дата"].dt.to_period("M").astype(str)

# Проверка качества: пропуски и дубликаты.
assert df["Сумма"].notna().all(), "В выручке есть пропуски"
assert not df["Заказ"].duplicated().any(), "Номера заказов повторяются"
print("Проверки пройдены: пропусков и дубликатов нет")
print()

# ---------------------------------------------------------------- 3. итоги
kpi = pd.Series({
    "Заказов": len(df),
    "Клиентов": df["Клиент"].nunique(),
    "Выручка": round(df["Сумма"].sum(), 2),
    "Средний чек": round(df["Сумма"].mean(), 2),
    "Максимальный заказ": round(df["Сумма"].max(), 2),
    "Средняя скидка, %": round(df["Скидка"].mean() * 100, 1),
})
print("Ключевые показатели:")
print(kpi.to_string())
print()

# ---------------------------------------------------------------- 4. разрезы
by_city = (
    df.groupby("Город")
    .agg(
        Заказов=("Заказ", "count"),
        Выручка=("Сумма", "sum"),
        Средний_чек=("Сумма", "mean"),
    )
    .sort_values("Выручка", ascending=False)
    .round(2)
)
print("По городам:")
print(by_city)
print()

by_month = (
    df.groupby("Месяц")
    .agg(Заказов=("Заказ", "count"), Выручка=("Сумма", "sum"))
    .round(2)
)
by_month["Рост_к_прошлому_месяцу, %"] = by_month["Выручка"].pct_change().mul(100).round(1)
print("По месяцам:")
print(by_month)
print()

top_clients = (
    df.groupby("Клиент")["Сумма"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .round(2)
    .rename("Выручка")
    .to_frame()
    .assign(Доля_от_общей=lambda d: (d["Выручка"] / df["Сумма"].sum() * 100).round(1))
)
print("Топ-5 клиентов:")
print(top_clients)
print()

pivot = pd.pivot_table(
    df,
    values="Сумма",
    index="Город",
    columns="Категория",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Итого",
).round(0)
print("Сводная таблица:")
print(pivot)
print()

# ---------------------------------------------------------------- 5. вывод
# Собираем всё в один Excel-файл: каждый разрез — отдельный лист.
report_path = OUT / "report_final.xlsx"
with pd.ExcelWriter(report_path) as writer:
    kpi.rename("Значение").to_frame().to_excel(writer, sheet_name="KPI")
    df.to_excel(writer, sheet_name="Данные", index=False)
    by_city.to_excel(writer, sheet_name="Города")
    by_month.to_excel(writer, sheet_name="Месяцы")
    top_clients.to_excel(writer, sheet_name="Топ клиентов")
    pivot.to_excel(writer, sheet_name="Сводная")

print(f"Отчёт сохранён: {report_path}")
print()

# ---------------------------------------------------------------- 6. проверка
saved = pd.read_excel(report_path, sheet_name=None)
print("Листы отчёта:", list(saved))
print()
print("Контроль: сумма по городам =", f"{saved['Города']['Выручка'].sum():,.2f}")
print("Контроль: выручка в KPI =", f"{kpi['Выручка']:,.2f}")
