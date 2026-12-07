"""
Пример 8: Работа с диапазонами
Перебор и обработка диапазонов ячеек
"""
from openpyxl import load_workbook

# Открываем файл с формулами
wb = load_workbook("example7_formulas.xlsx")
ws = wb.active

print("\nПример 8: Работа с диапазонами")

# Перебор диапазона по строкам
print("\nДанные по строкам:")
for row in ws.iter_rows(min_row=2, max_row=5, min_col=1, max_col=4, values_only=True):
    print(f"  {row}")

# Перебор по столбцам
print("\nСтолбец 'Товар':")
for cell in ws["A2:A5"]:
    print(f"  {cell[0].value}")

# Доступ к диапазону как к кортежу кортежей
print("\nДиапазон A2:C5:")
range_data = ws["A2:C5"]
for row in range_data:
    for cell in row:
        print(f"  {cell.value}", end="\t")
    print()

# Использование values_only
print("\nТолько значения (values_only=True):")
for row in ws.iter_rows(min_row=2, max_row=5, values_only=True):
    print(f"  {list(row)}")
