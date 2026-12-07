"""Одноразовый скрипт объединения python_docs и haskell_docs в единый сайт docs/.

Запуск из корня проекта:
    python scripts/merge_site.py

Скрипт:
  1. переносит python_docs/ -> docs/python/ и haskell_docs/ -> docs/haskell/;
  2. удаляет устаревшие .nav и вложенный mkdocs.yml;
  3. переносит самостоятельные работы в docs/haskell/assignments/;
  4. переносит варианты (PDF/HTML) и styles.css туда же.

Скрипт безопасен для повторного запуска: если docs/python или docs/haskell уже
существуют, он завершится с сообщением об ошибке, ничего не удаляя.
"""

from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def fail(message: str) -> None:
    print(f"ОШИБКА: {message}")
    sys.exit(1)


def merge_dir(source: Path, target: Path) -> None:
    """Переносит содержимое source в target, не затирая существующие файлы."""
    if not source.exists():
        fail(f"не найдена папка {source.relative_to(ROOT)}")
    target.mkdir(parents=True, exist_ok=True)
    for item in source.iterdir():
        destination = target / item.name
        if destination.exists():
            fail(f"конфликт: {destination.relative_to(ROOT)} уже существует")
        shutil.move(str(item), str(destination))
    source.rmdir()
    print(f"  {source.name}/ -> {target.relative_to(ROOT)}/")


def remove_if_exists(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path)
        print(f"  удалена папка {path.relative_to(ROOT)}/")
    elif path.exists():
        path.unlink()
        print(f"  удалён файл {path.relative_to(ROOT)}")


def move_file(source: Path, target: Path) -> None:
    if not source.exists():
        print(f"  пропущено (нет файла): {source.relative_to(ROOT)}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(target))
    print(f"  {source.name} -> {target.relative_to(ROOT)}")


def main() -> None:
    print("Объединение курсов в единый сайт docs/ ...")

    DOCS.mkdir(exist_ok=True)
    merge_dir(ROOT / "python_docs", DOCS / "python")
    merge_dir(ROOT / "haskell_docs", DOCS / "haskell")

    # Устаревшие файлы навигации и отдельная конфигурация Haskell
    remove_if_exists(DOCS / "python" / ".nav")
    remove_if_exists(DOCS / "haskell" / ".nav")
    remove_if_exists(DOCS / "haskell" / "mkdocs.yml")

    # Самостоятельные работы: topics/examples/assignments.md -> assignments/index.md
    assignments_source = DOCS / "haskell" / "topics" / "examples" / "assignments.md"
    assignments_dir = DOCS / "haskell" / "assignments"
    assignments_dir.mkdir(exist_ok=True)
    if assignments_source.exists():
        shutil.move(str(assignments_source), str(assignments_dir / "index.md"))
        print("  topics/examples/assignments.md -> docs/haskell/assignments/index.md")
    else:
        print("  пропущено: topics/examples/assignments.md уже перенесён")

    # Пустая папка examples/ после переноса
    examples_dir = DOCS / "haskell" / "topics" / "examples"
    if examples_dir.exists() and not any(examples_dir.iterdir()):
        examples_dir.rmdir()
        print("  удалена пустая папка docs/haskell/topics/examples/")

    # Варианты работ и общий styles.css для HTML-версий.
    # PDF-файлы называются «Вариант N.pdf» — переименовываем в variantN.pdf,
    # чтобы ссылки на сайте были одинаковыми для PDF и HTML.
    move_file(ROOT / "styles.css", assignments_dir / "styles.css")
    for number in range(1, 6):
        move_file(
            ROOT / f"variant{number}.html",
            assignments_dir / f"variant{number}.html",
        )
        move_file(
            ROOT / f"Вариант {number}.pdf",
            assignments_dir / f"variant{number}.pdf",
        )

    print()
    print("Готово. Проверьте сборку:")
    print("  pip install -r requirements.txt")
    print("  mkdocs serve")


if __name__ == "__main__":
    main()
