"""Пример 14. Запись результатов: Excel, CSV, несколько листов.

Что показывает:
  - to_csv с кодировкой и разделителем;
  - to_excel с index=False;
  - ExcelWriter и несколько листов в одном файле;
  - добавление листа в существующий файл (mode="a");
  - форматирование чисел и дат при записи;
  - чтение записанного файла обратно для проверки.

Нужны файлы: data/sales.xlsx, data/students.xlsx.
Результаты сохраняются в output/.

Запуск:
    python 14_export.py
"""
import pandas as pd

from common import DATA, OUT

orders = pd.read_excel(DATA / "sales.xlsx", sheet_name="Заказы")
students = pd.read_excel(DATA / "students.xlsx", sheet_name="Студенты")
orders["Сумма"] = orders["Количество"] * orders["Цена"] * (1 - orders["Скидка"])

# ---------------------------------------------------------------- CSV
csv_path = OUT / "orders.csv"
orders.to_csv(csv_path, index=False, encoding="utf-8-sig")
print(f"CSV сохранён: {csv_path}")

# encoding="utf-8-sig" добавляет BOM — Excel откроет кириллицу без «кракозябр».
# index=False убирает лишний столбец с номерами строк.

# Разделитель «;» нужен, если Excel настроен на русскую локаль.
semicolon_path = OUT / "orders_semicolon.csv"
orders.to_csv(semicolon_path, index=False, sep=";", encoding="utf-8-sig")
print(f"CSV с «;»: {semicolon_path}")
print()

# Проверяем, что файл читается обратно.
check = pd.read_csv(semicolon_path, sep=";", encoding="utf-8-sig")
print("Прочитали обратно, shape:", check.shape)
print(check.head(2))
print()

# ---------------------------------------------------------------- Excel
xlsx_path = OUT / "report.xlsx"
orders.to_excel(xlsx_path, index=False, sheet_name="Заказы")
print(f"Excel сохранён: {xlsx_path}")
print()

# Несколько листов в одном файле.
by_city = orders.groupby("Город").agg(
    Заказов=("Заказ", "count"),
    Выручка=("Сумма", "sum"),
).round(2)

with pd.ExcelWriter(OUT / "report_multi.xlsx") as writer:
    orders.to_excel(writer, sheet_name="Заказы", index=False)
    by_city.to_excel(writer, sheet_name="Итоги")
    students.to_excel(writer, sheet_name="Студенты", index=False)
print("Многолистовой файл: report_multi.xlsx")
print()

# Проверяем список листов.
sheets = pd.read_excel(OUT / "report_multi.xlsx", sheet_name=None)
print("Листы в файле:", list(sheets))
print("Строк на листе «Итоги»:", len(sheets["Итоги"]))
print()

# ---------------------------------------------------------------- добавление на лист
# mode="a" дописывает новый лист в уже существующий файл (нужен openpyxl).
# if_sheet_exists="replace" перезаписывает лист, если он уже там есть.
extra = orders.nlargest(3, "Сумма")[["Заказ", "Клиент", "Сумма"]]
with pd.ExcelWriter(
    OUT / "report_multi.xlsx",
    mode="a",
    if_sheet_exists="replace",
) as writer:
    extra.to_excel(writer, sheet_name="Топ-3", index=False)
print("Добавили лист «Топ-3»:")
print(pd.ExcelFile(OUT / "report_multi.xlsx").sheet_names)
print()

# ---------------------------------------------------------------- форматирование
# Даты и числа можно заранее привести к удобному виду: pandas запишет их как есть.
formatted = orders.copy()
formatted["Дата"] = formatted["Дата"].dt.strftime("%d.%m.%Y")
formatted["Сумма"] = formatted["Сумма"].round(2)
formatted["Скидка"] = (formatted["Скидка"] * 100).round(0).astype(int).astype(str) + " %"

formatted.to_excel(OUT / "orders_formatted.xlsx", index=False, sheet_name="Заказы")
print("Форматированный файл: orders_formatted.xlsx")
print(formatted[["Дата", "Заказ", "Сумма", "Скидка"]].head(3).to_string(index=False))
print()

# ---------------------------------------------------------------- сводка
print("Все файлы в output:")
for path in sorted(OUT.iterdir()):
    print(f"  {path.name:<24} {path.stat().st_size:>7} байт")
