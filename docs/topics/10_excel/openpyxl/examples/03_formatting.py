"""
Пример 3: Форматирование ячеек
Применяет шрифты, цвета и границы
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

wb = Workbook()
ws = wb.active
ws.title = "Отчёт"

# Определяем стили
header_font = Font(bold=True, size=12, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
good_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
bad_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)
center_align = Alignment(horizontal="center", vertical="center")

# Добавляем данные
ws.append(["Студент", "Балл", "Статус"])
ws.append(["Алексей", 4.5, ""])
ws.append(["Мария", 3.0, ""])
ws.append(["Иван", 2.5, ""])

# Форматируем заголовок
for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center_align
    cell.border = thin_border

# Форматируем данные и определяем статус
for row in ws.iter_rows(min_row=2, max_row=4, min_col=1, max_col=2):
    for cell in row:
        cell.alignment = center_align
        cell.border = thin_border

    # Определяем статус по баллу
    if row[1].value >= 4.0:
        ws.cell(row=row[1].row, column=3).value = "Отлично"
        ws.cell(row=row[1].row, column=3).fill = good_fill
    elif row[1].value >= 3.0:
        ws.cell(row=row[1].row, column=3).value = "Удовл."
    else:
        ws.cell(row=row[1].row, column=3).value = "Неуд."
        ws.cell(row=row[1].row, column=3).fill = bad_fill

wb.save("example3_formatted.xlsx")
print("\nПример 3: Файл с форматированием создан!")
