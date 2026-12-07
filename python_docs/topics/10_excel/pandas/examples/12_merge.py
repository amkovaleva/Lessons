"""Пример 12. Объединение таблиц: merge, join, concat.

Что показывает:
  - merge по общему столбцу (inner / left / outer);
  - validate и indicator — проверка качества соединения;
  - проверку, что соединение не размножило строки;
  - merge_asof — соединение по ближайшей дате;
  - concat по строкам и по столбцам;
  - join по индексу.

Нужен файл: data/sales.xlsx (листы «Заказы» и «Товары»).

Запуск:
    python 12_merge.py
"""
import pandas as pd

from common import DATA

orders = pd.read_excel(DATA / "sales.xlsx", sheet_name="Заказы")
products = pd.read_excel(DATA / "sales.xlsx", sheet_name="Товары")

orders["Сумма"] = orders["Количество"] * orders["Цена"] * (1 - orders["Скидка"])

print("Заказы:")
print(orders[["Заказ", "Категория", "Сумма"]].head(3))
print()
print("Справочник категорий:")
print(products)
print()

# ---------------------------------------------------------------- merge
# how="left" сохраняет все заказы, добавляя данные справочника.
merged = orders.merge(products, on="Категория", how="left")
print("merge how='left':")
print(merged[["Заказ", "Категория", "Сумма", "Поставщик", "Ставка_НДС"]].head())
print()

# Проверка: merge не должен размножать строки. Если len вырос — ключ не уникален.
print("Строк до:", len(orders), "после:", len(merged))
print()

# validate="many_to_one" заставит pandas упасть, если справочник не уникален
# по ключу. indicator=True добавляет столбец _merge: откуда взялась строка.
checked = orders.merge(
    products,
    on="Категория",
    how="left",
    validate="many_to_one",
    indicator=True,
)
print("indicator=True — все ли строки нашли пару:")
print(checked["_merge"].value_counts().to_string())
print()

# how="inner" оставит только совпавшие ключи.
print("merge how='inner':", len(orders.merge(products, on="Категория", how="inner")), "строк")
print()

# how="outer" сохранит всё, включая категории без заказов.
extra = pd.DataFrame({
    "Категория": ["Спорт"],
    "Ставка_НДС": [0.2],
    "Поставщик": ["Спортмастер"],
})
full_catalog = pd.concat([products, extra], ignore_index=True)
outer = orders.merge(full_catalog, on="Категория", how="outer")
print("merge how='outer' — появится «Спорт» без заказов:")
print(outer.loc[outer["Заказ"].isna(), ["Заказ", "Категория", "Поставщик"]])
print()

# Разные имена ключей задаются через left_on / right_on.
other = products.rename(columns={"Категория": "Раздел"})
print("merge с разными именами ключей:")
print(
    orders.merge(other, left_on="Категория", right_on="Раздел", how="left")[
        ["Категория", "Раздел", "Поставщик"]
    ].head(3)
)
print()

# ---------------------------------------------------------------- merge_asof
# Соединение по ближайшей дате: полезно для курсов валют, тарифов и т.п.
rates = pd.DataFrame({
    "Дата": pd.to_datetime(["2026-01-01", "2026-01-15", "2026-02-01"]),
    "Курс": [90.0, 92.5, 95.0],
}).sort_values("Дата")

orders_by_date = orders[["Дата", "Заказ"]].sort_values("Дата")
asof = pd.merge_asof(orders_by_date, rates, on="Дата", direction="backward")
print("merge_asof — курс на дату заказа:")
print(asof.head(8).to_string(index=False))
print()

# ---------------------------------------------------------------- concat
# concat по строкам: например, заказы за январь и февраль.
jan = orders[orders["Дата"].dt.month == 1]
feb = orders[orders["Дата"].dt.month == 2]
both = pd.concat([jan, feb], ignore_index=True)
print("concat по строкам:", len(jan), "+", len(feb), "=", len(both))
print("Индекс пересобран:", both.index[:5].tolist())
print()

# concat по столбцам: две таблицы с одинаковым индексом.
totals = orders.groupby("Город")["Сумма"].sum().rename("Выручка")
counts = orders.groupby("Город")["Заказ"].count().rename("Заказов")
side_by_side = pd.concat([totals, counts], axis=1)
print("concat по столбцам:")
print(side_by_side.round(0))
print()

# ---------------------------------------------------------------- join
# join соединяет по индексу.
left = orders.set_index("Заказ")[["Клиент", "Сумма"]]
right = pd.DataFrame(
    {"Доставка": [300, 500, 0]},
    index=[1001, 1002, 1003],
)
print("join по индексу:")
print(left.join(right, how="left").head(5))
