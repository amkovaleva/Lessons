"""
Пример 4: Числовые и датные форматы
Показывает форматирование чисел, денег и дат
"""
from openpyxl import Workbook
from datetime import datetime

wb = Workbook()
ws = wb.active
ws.title = "Форматы"

# Заголовок
ws.append(["Элемент", "Значение", "Формат"])

# Числа
ws.append(["Целое число", 12345, "0"])
ws.cell(row=2, column=2).number_format = "0"

# Дробное число
ws.append(["Дробное", 3.14159, "0.00"])
ws.cell(row=3, column=2).number_format = "0.00"

# Деньги
ws.append(["Зарплата", 75000, "#,##0 ₽"])
ws.cell(row=4, column=2).number_format = "#,##0 ₽"

# Процент
ws.append(["Выполнение", 0.85, "0%"])
ws.cell(row=5, column=2).number_format = "0%"

# Дата
ws.append(["Дата", datetime.now(), "DD.MM.YYYY HH:MM"])
ws.cell(row=6, column=2).number_format = "DD.MM.YYYY HH:MM"

# Настройка ширины столбцов
ws.column_dimensions["A"].width = 20
ws.column_dimensions["B"].width = 20
ws.column_dimensions["C"].width = 20

wb.save("example4_formats.xlsx")
print("\nПример 4: Файл с форматами создан!")
