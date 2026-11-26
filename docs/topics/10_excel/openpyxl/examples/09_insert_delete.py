"""
Пример 9: Вставка и удаление строк/столбцов
Демонстрирует динамическое изменение структуры листа
"""
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Данные"

# Исходные данные
ws.append(["ID", "Имя", "Оценка"])
ws.append([1, "Алексей", 4.5])
ws.append([2, "Мария", 4.8])
ws.append([3, "Иван", 3.9])

print("\nПример 9: Исходные данные:")
for row in ws.iter_rows(values_only=True):
    print(f"  {row}")

# Вставляем строку после первого студента
ws.insert_rows(2)
ws["A2"] = 1.5
ws["B2"] = "Ольга"
ws["C2"] = 4.2

# Вставляем столбец "Статус" после "Оценка"
ws.insert_cols(4)
ws.cell(row=1, column=4, value="Статус")

# Заполняем статусы
for row in ws.iter_rows(min_row=2, max_row=4, min_col=4, max_col=4):
    score = row[0].row  # получаем номер строки
    score_val = ws.cell(row=score, column=3).value
    if score_val >= 4.5:
        ws.cell(row=score, column=4, value="Отлично")
    elif score_val >= 4.0:
        ws.cell(row=score, column=4, value="Хорошо")
    else:
        ws.cell(row=score, column=4, value="Удовл.")

# Удаляем строку с ID=3
for row in ws.iter_rows(min_row=2, max_row=5, min_col=1, max_col=1):
    if row[0].value == 3:
        ws.delete_rows(row[0].row)
        break

print("\nДанные после изменений:")
for row in ws.iter_rows(values_only=True):
    print(f"  {row}")

wb.save("example9_insert_delete.xlsx")
print("\nФайл сохранён!")
