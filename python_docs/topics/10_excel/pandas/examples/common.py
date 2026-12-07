"""Общие пути и подготовка данных для примеров pandas.

При импорте проверяет, что учебные файлы на месте, и при необходимости
создаёт их из CSV-источников (data/generate_data.py). Поэтому примеры можно
запускать сразу после установки pandas и openpyxl.
"""
import importlib.util
from pathlib import Path

EXAMPLES_DIR = Path(__file__).resolve().parent
DATA = EXAMPLES_DIR / "data"
OUT = EXAMPLES_DIR / "output"

NEEDED = ("students.xlsx", "sales.xlsx", "students_semicolon.csv")


def _run_generator() -> None:
    """Вызывает data/generate_data.py как модуль."""
    script = DATA / "generate_data.py"
    spec = importlib.util.spec_from_file_location("generate_data", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.build_all()


def ensure_data() -> None:
    """Создаёт учебные файлы, если их ещё нет."""
    if all((DATA / name).exists() for name in NEEDED):
        return
    try:
        _run_generator()
        print(f"Созданы учебные файлы в {DATA}")
    except ImportError as exc:  # обычно нет openpyxl
        raise SystemExit(
            "Не хватает пакета для записи Excel. Установите его:\n"
            "    pip install openpyxl\n"
            f"Исходная ошибка: {exc}"
        ) from exc


ensure_data()
OUT.mkdir(exist_ok=True)
