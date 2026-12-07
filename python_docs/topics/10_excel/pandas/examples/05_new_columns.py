"""Пример 05. Новые столбцы: assign, apply, map, where, cut, pipe.

Что показывает:
  - арифметику над столбцами;
  - apply со своей функцией и по строкам (axis=1);
  - map по словарю (категории -> подписи);
  - where / mask для условной замены;
  - np.select для нескольких условий сразу;
  - категориальный тип, cut / qcut, pipe.

Нужен файл: data/sales.xlsx.

Запуск:
    python 05_new_columns.py
"""
import numpy as np
import pandas as pd

from common import DATA

orders = pd.read_excel(DATA / "sales.xlsx", sheet_name="Заказы")

# ---------------------------------------------------------------- арифметика
orders["Сумма"] = orders["Количество"] * orders["Цена"] * (1 - orders["Скидка"])
orders["НДС"] = orders["Сумма"] * 0.2
print(orders[["Заказ", "Количество", "Цена", "Сумма", "НДС"]].head())
print()

# ---------------------------------------------------------------- assign
# assign возвращает новую таблицу, не меняя исходную. Удобно в цепочках.
with_vat = orders.assign(Сумма_с_НДС=lambda d: d["Сумма"] + d["НДС"])
print("Через assign:")
print(with_vat[["Заказ", "Сумма", "Сумма_с_НДС"]].head(3))
print()

# ---------------------------------------------------------------- apply
def size_label(amount: float) -> str:
    """Размер заказа по сумме."""
    if amount >= 3000:
        return "крупный"
    if amount >= 1000:
        return "средний"
    return "мелкий"


orders["Размер"] = orders["Сумма"].apply(size_label)
print("apply со своей функцией:")
print(orders[["Заказ", "Сумма", "Размер"]].head(6))
print()

# То же короче через lambda (но читаемость падает, если условий много).
orders["Размер_2"] = orders["Сумма"].apply(
    lambda x: "крупный" if x >= 3000 else "не крупный"
)
print(orders["Размер_2"].value_counts())
print()

# apply по строкам: axis=1 передаёт в функцию всю строку как Series.
orders["Описание"] = orders.apply(
    lambda row: f"{row['Клиент']}: {row['Категория']} × {row['Количество']}",
    axis=1,
)
print(orders["Описание"].head(3))
print()

# ---------------------------------------------------------------- map
# map переводит значения по словарю — идеально для замены кодов на подписи.
city_region = {
    "Москва": "Центр",
    "Казань": "Поволжье",
    "Самара": "Поволжье",
}
orders["Регион"] = orders["Город"].map(city_region)
print("map по словарю:")
print(orders[["Город", "Регион"]].drop_duplicates().sort_values("Город"))
print()

# ---------------------------------------------------------------- where / mask
# where(условие, иначе) оставляет значение там, где условие True.
orders["Скидка_с_потолком"] = orders["Скидка"].where(orders["Скидка"] <= 0.1, 0.1)
print("Ограничили скидку 10%:")
print(orders[["Заказ", "Скидка", "Скидка_с_потолком"]].head(6))
print()

# mask — наоборот: заменяет там, где условие True.
orders["Город_mask"] = orders["Город"].mask(orders["Город"] == "Самара", "Другой")
print("mask заменил Самару:")
print(orders["Город_mask"].value_counts())
print()

# ---------------------------------------------------------------- np.select
# Несколько условий: получаем коды 0/1/2 и переводим их в подписи.
conditions = [
    orders["Сумма"] >= 3000,
    orders["Сумма"] >= 1000,
]
orders["Класс"] = np.select(conditions, ["A", "B"], default="C")
print("np.select:")
print(orders["Класс"].value_counts().sort_index())
print()

# ---------------------------------------------------------------- типы
# Иногда столбец нужно явно привести к числу или строке.
orders["Скидка_проценты"] = (orders["Скидка"] * 100).round(0).astype(int)
print(orders["Скидка_проценты"].head())
print("dtype:", orders["Скидка_проценты"].dtype)
print()

# ---------------------------------------------------------------- категории
# category экономит память и задаёт порядок сортировки.
orders["Категория"] = orders["Категория"].astype("category")
print("Категории:", orders["Категория"].cat.categories.tolist())
print("Коды:", orders["Категория"].cat.codes.tolist()[:6])
print()

# Порядок можно задать явно — тогда сортировка идёт по смыслу, а не по алфавиту.
size_order = ["мелкий", "средний", "крупный"]
orders["Размер"] = pd.Categorical(orders["Размер"], categories=size_order, ordered=True)
print("Сортировка по заданному порядку:")
print(orders.sort_values("Размер")["Размер"].value_counts().sort_index())
print()

# ---------------------------------------------------------------- cut / qcut
# cut режет числовой диапазон на равные интервалы.
orders["Ценовой_сегмент"] = pd.cut(
    orders["Цена"],
    bins=[0, 1000, 3000, 10_000],
    labels=["до 1000", "1000-3000", "дороже 3000"],
)
print("cut по фиксированным границам:")
print(orders["Ценовой_сегмент"].value_counts().sort_index())
print()

# qcut режет на равные по количеству строк группы (квартили).
orders["Квартиль_суммы"] = pd.qcut(orders["Сумма"], q=4, labels=["Q1", "Q2", "Q3", "Q4"])
print("qcut на 4 равные группы:")
print(orders["Квартиль_суммы"].value_counts().sort_index())
print()

# ---------------------------------------------------------------- pipe
# pipe прогоняет таблицу через функцию — удобно для длинных цепочек.
def add_markup(df: pd.DataFrame, rate: float = 0.05) -> pd.DataFrame:
    """Добавляет столбец с наценкой."""
    return df.assign(С_наценкой=(df["Сумма"] * (1 + rate)).round(2))


print("pipe:")
print(
    orders.pipe(add_markup, rate=0.1)[["Заказ", "Сумма", "С_наценкой"]]
    .head(3)
    .to_string(index=False)
)
