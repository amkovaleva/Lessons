"""
Пример 6: Объединение ячеек
Демонстрирует объединение ячеек и выравнивание
"""
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment

wb = Workbook()
ws = wb.active
ws.title = "Расписание"

# Заголовок с объединением
ws.merge_cells("A1:E1")
ws["A1"].value = "Расписание занятий"
ws["A1"].font = Font(bold=True, size=16)
ws["A1"].alignment = Alignment(horizontal="center")

# Подзаголовок
ws.merge_cells("A2:E2")
ws["A2"].value = "Неделя 1"
ws["A2"].alignment = Alignment(horizontal="center")

# Шапка таблицы
days = ["Время", "Понедельник", "Вторник", "Среда", "Четверг"]
for col, day in enumerate(days, 1):
    cell = ws.cell(row=4, column=col, value=day)
    cell.font = Font(bold=True)
    cell.alignment = Alignment(horizontal="center")

# Данные
schedule = [
    ["09:00-10:30", "Математика", "Физика", "Python", "Математика"],
    ["11:00-12:30", "Python", "Физика", "Python", "Математика"],
    ["13:30-15:00", "Лингвистика", "Математика", "Python", "Python"],
]

for row_idx, row_data in enumerate(schedule, 5):
    for col_idx, value in enumerate(row_data, 1):
        cell = ws.cell(row=row_idx, column=col_idx, value=value)
        cell.alignment = Alignment(horizontal="center")

# Настройка ширины столбцов
ws.column_dimensions["A"].width = 15
ws.column_dimensions["B"].width = 18
ws.column_dimensions["C"].width = 18
ws.column_dimensions["D"].width = 18
ws.column_dimensions["E"].width = 18

wb.save("example6_merged.xlsx")
print("\nПример 6: Файл с объединёнными ячейками создан!")
