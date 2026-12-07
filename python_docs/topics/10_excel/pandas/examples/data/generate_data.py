"""Собирает учебные файлы для примеров pandas.

Источник данных — CSV-файлы рядом с этим скриптом (разделитель «,»):

    students.csv           студенты (10 строк, есть пропуски и дубликат)
    marks.csv              оценки в «длинном» формате
    orders.csv             12 заказов за январь-февраль 2026
    products.csv           справочник категорий
    daily.csv              выручка по дням

Скрипт собирает из них:

    students.xlsx          листы «Студенты» и «Оценки»
    sales.xlsx             листы «Заказы», «Товары», «Продажи_по_дням»
    students_semicolon.csv копия students.csv с разделителем «;»

Запуск (из папки examples):
    python data/generate_data.py

Требуется openpyxl:  pip install pandas openpyxl
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent


def _read(name: str, **kwargs) -> pd.DataFrame:
    """Читает CSV с разделителем «,» из папки data."""
    return pd.read_csv(HERE / name, encoding="utf-8-sig", **kwargs)


def build_all() -> None:
    """Создаёт xlsx и вспомогательный CSV рядом со скриптом."""
    students = _read("students.csv", parse_dates=["Дата_зачисления"])
    marks = _read("marks.csv")
    orders = _read("orders.csv", parse_dates=["Дата"])
    products = _read("products.csv")
    daily = _read("daily.csv", parse_dates=["Дата"])

    with pd.ExcelWriter(HERE / "students.xlsx") as writer:
        students.to_excel(writer, sheet_name="Студенты", index=False)
        marks.to_excel(writer, sheet_name="Оценки", index=False)

    with pd.ExcelWriter(HERE / "sales.xlsx") as writer:
        orders.to_excel(writer, sheet_name="Заказы", index=False)
        products.to_excel(writer, sheet_name="Товары", index=False)
        daily.to_excel(writer, sheet_name="Продажи_по_дням", index=False)

    # Вариант для Excel с русской локалью: разделитель «;» и BOM.
    students.to_csv(
        HERE / "students_semicolon.csv",
        index=False,
        sep=";",
        encoding="utf-8-sig",
    )

    print(f"Готово. Файлы созданы в {HERE}")
    print("  students.xlsx, sales.xlsx, students_semicolon.csv")


if __name__ == "__main__":
    build_all()
