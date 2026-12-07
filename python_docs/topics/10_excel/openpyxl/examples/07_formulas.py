"""
Пример 7: Вставка формул
Добавляет Excel-формулы для автоматических вычислений
"""
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Формулы"

# Данные
ws.append(["Товар", "Количество", "Цена", "Сумма"])
ws.append(["Ноутбук", 10, 45000, ""])
ws.append(["Мышь", 50, 1500, ""])
ws.append(["Клавиатура", 30, 3000, ""])
ws.append(["Монитор", 5, 25000, ""])

# Формула суммы в столбце D
for row in range(2, 6):
    ws.cell(row=row, column=4).value = f"=B{row}*C{row}"

# Итого
ws.append(["", "", "ИТОГО:", "=СУММ(D2:D5)"])

# Среднее
ws.append(["", "", "СРЕДНЕЕ:", "=СРЗНАЧ(D2:D5)"])

# Настройка формата денег
for row in range(2, 6):
    ws.cell(row=row, column=3).number_format = "#,##0"
    ws.cell(row=row, column=4).number_format = "#,##0"

wb.save("example7_formulas.xlsx")
print("\nПример 7: Файл с формулами создан!")
