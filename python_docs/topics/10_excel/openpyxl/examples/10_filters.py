"""
Пример 10: Закрепление панелей и автофильтр
Показывает настройку отображения листа
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

wb = Workbook()
ws = wb.active
ws.title = "Данные"

# Стили
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

# Данные
ws.append(["Имя", "Группа", "Python", "Математика", "Физика"])
ws.append(["Алексей", "ИТ-101", 4.5, 4.0, 3.8])
ws.append(["Мария", "ИТ-101", 4.8, 4.9, 4.5])
ws.append(["Иван", "ИТ-102", 3.9, 4.2, 3.5])
ws.append(["Елена", "ИТ-102", 4.2, 4.5, 4.0])

# Форматируем заголовок
for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill

# Закрепляем строку заголовков
ws.freeze_panes = "A2"

# Включаем автофильтр
ws.auto_filter.ref = ws.dimensions

# Настройка ширины столбцов
ws.column_dimensions["A"].width = 15
ws.column_dimensions["B"].width = 12
ws.column_dimensions["C"].width = 10
ws.column_dimensions["D"].width = 12
ws.column_dimensions["E"].width = 10

wb.save("example10_filters.xlsx")
print("\nПример 10: Файл с фильтром и закреплёнными панелями создан!")
