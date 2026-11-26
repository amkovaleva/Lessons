"""
Пример 2: Чтение данных из Excel
Читает файл Excel и выводит содержимое
"""
from openpyxl import load_workbook

# Открываем файл
wb = load_workbook("example1_students.xlsx")

# Получаем активный лист
ws = wb.active
print(f"\nПример 2: Лист '{ws.title}'")
print(f"Размер: {ws.max_row} строк × {ws.max_column} столбцов")

# Выводим заголовки
print("\nЗаголовки:")
for cell in ws[1]:
    print(f"  {cell.value}", end="")
print()

# Выводим данные построчно
print("\nДанные:")
for row in ws.iter_rows(min_row=2, values_only=True):
    print(f"  {row}")

# Выводим конкретную ячейку
print(f"\nПервый студент: {ws['A2'].value} {ws['B2'].value}")
