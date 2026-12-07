"""Сборка PDF-вариантов из HTML через headless Microsoft Edge.

Запуск из корня проекта:
    python scripts/make_pdfs.py

Файлы создаются в корне как «Вариант N.pdf» — именно такие имена ожидает
scripts/merge_site.py, который затем переименует их в variantN.pdf.
"""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def main() -> int:
    if not EDGE.exists():
        print(f"ОШИБКА: не найден Microsoft Edge: {EDGE}")
        return 1

    for number in range(1, 6):
        html = ROOT / f"variant{number}.html"
        pdf = ROOT / f"Вариант {number}.pdf"
        if not html.exists():
            print(f"ОШИБКА: не найден {html.name}")
            return 1
        command = [
            str(EDGE),
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf}",
            html.resolve().as_uri(),
        ]
        print(f"  {html.name} -> {pdf.name}")
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode != 0 or not pdf.exists():
            print("ОШИБКА при сборке PDF:")
            print(result.stdout)
            print(result.stderr)
            return 1

    print("Готово: создано 5 PDF.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
