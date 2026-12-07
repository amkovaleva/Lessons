"""Запускает все 15 примеров подряд — удобно для быстрой демонстрации.

Обычно примеры запускают по одному:
    python 01_series_dataframe.py

А этот файл выполняет их последовательно и печатает заголовок перед каждым.

Запуск:
    python pandas_tour.py
"""
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent

EXAMPLES = [
    "01_series_dataframe.py",
    "02_read_excel.py",
    "03_select_loc_iloc.py",
    "04_filter.py",
    "05_new_columns.py",
    "06_sort_rank.py",
    "07_missing.py",
    "08_cleaning.py",
    "09_statistics.py",
    "10_groupby.py",
    "11_pivot.py",
    "12_merge.py",
    "13_timeseries.py",
    "14_export.py",
    "15_report.py",
]

for name in EXAMPLES:
    title = name.removesuffix(".py").replace("_", " ")
    print("\n" + "#" * 70)
    print(f"# {title}")
    print("#" * 70 + "\n")
    runpy.run_path(str(HERE / name), run_name="__main__")
