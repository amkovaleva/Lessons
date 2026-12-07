"""Пример 09. Статистика и описательные показатели.

Что показывает:
  - describe по числовым и категориальным столбцам;
  - mean, median, std, var, quantile;
  - mode, value_counts, unique, nunique;
  - корреляцию, дисперсию и коэффициент вариации;
  - cumsum и накопленные итоги.

Нужен файл: data/sales.xlsx.

Запуск:
    python 09_statistics.py
"""
import pandas as pd

from common import DATA

orders = pd.read_excel(DATA / "sales.xlsx", sheet_name="Заказы")
orders["Сумма"] = orders["Количество"] * orders["Цена"] * (1 - orders["Скидка"])

# ---------------------------------------------------------------- describe
print("describe по числовым столбцам:")
print(orders[["Количество", "Цена", "Скидка", "Сумма"]].describe().round(2))
print()

# include="all" добавляет категориальные столбцы.
print("describe(include='all') — категориальные тоже:")
print(orders[["Город", "Категория"]].describe())
print()

# ---------------------------------------------------------------- показатели
amount = orders["Сумма"]
print(f"Сумма продаж:   {amount.sum():,.0f}")
print(f"Средний чек:    {amount.mean():.2f}")
print(f"Медиана:        {amount.median():.2f}")
print(f"Стандартное отклонение: {amount.std():.2f}")
print(f"Минимум:        {amount.min():.2f}")
print(f"Максимум:       {amount.max():.2f}")
print()

# Квантили: 25% заказов дешевле 25-го процентиля и т.д.
print("Квантили:")
print(amount.quantile([0.1, 0.25, 0.5, 0.75, 0.9]).round(2))
print()

# Мода — самое частое значение.
print("Самый частый город (mode):", orders["Город"].mode().tolist())
print()

# ---------------------------------------------------------------- частоты
print("value_counts по категориям:")
print(orders["Категория"].value_counts())
print()

# normalize=True даёт доли вместо абсолютных чисел.
print("Доли категорий:")
print(orders["Категория"].value_counts(normalize=True).round(3))
print()

print("Уникальные города:", orders["Город"].unique().tolist())
print("Сколько уникальных клиентов:", orders["Клиент"].nunique())
print()

# ---------------------------------------------------------------- корреляция
corr = orders[["Количество", "Цена", "Скидка", "Сумма"]].corr().round(2)
print("Корреляционная матрица:")
print(corr)
print()

print("Связь цены и количества:", round(orders["Цена"].corr(orders["Количество"]), 2))
print()

# Дисперсия, размах и коэффициент вариации — устойчивость показателя.
print(f"Дисперсия суммы: {amount.var():,.0f}")
print(f"Размах:          {amount.max() - amount.min():,.0f}")
print(f"Коэф. вариации:  {amount.std() / amount.mean():.0%}")
print()

# Среднее по группам через agg — сравнение сегментов.
print("Средний чек и разброс по категориям:")
print(
    orders.groupby("Категория")["Сумма"]
    .agg(["mean", "std", "min", "max"])
    .round(1)
)
print()

# ---------------------------------------------------------------- накопленные
by_date = (
    orders[["Дата", "Сумма"]]
    .sort_values("Дата")
    .assign(Накопленно=lambda d: d["Сумма"].cumsum())
)
print("Накопленная выручка по датам:")
print(by_date.head(8).to_string(index=False))
print()

# Кумулятивный максимум — рекорд продаж на текущий момент.
orders_sorted = orders.sort_values("Дата").copy()
orders_sorted["Рекорд"] = orders_sorted["Сумма"].cummax()
print("Рекорд продаж:")
print(orders_sorted[["Дата", "Сумма", "Рекорд"]].head(6).to_string(index=False))
