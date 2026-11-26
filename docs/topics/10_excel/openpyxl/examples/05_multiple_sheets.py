"""
Пример 5: Работа с несколькими листами
Создаёт книгу с несколькими связанными листами
"""
from openpyxl import Workbook

wb = Workbook()

# Лист 1: Студенты
ws1 = wb.active
ws1.title = "Студенты"
ws1.append(["ID", "Имя", "Группа"])
ws1.append([1, "Алексей", "ИТ-101"])
ws1.append([2, "Мария", "ИТ-101"])
ws1.append([3, "Иван", "ИТ-102"])

# Лист 2: Оценки
ws2 = wb.create_sheet("Оценки")
ws2.append(["ID", "Предмет", "Балл"])
ws2.append([1, "Python", 4.5])
ws2.append([1, "Математика", 4.0])
ws2.append([2, "Python", 4.8])
ws2.append([2, "Математика", 4.9])
ws2.append([3, "Python", 3.9])

# Лист 3: Сводка
ws3 = wb.create_sheet("Сводка")
ws3.append(["Группа", "Средний балл"])

# Вычисляем средний балл по группам
group_data = {"ИТ-101": [4.5, 4.0, 4.8, 4.9], "ИТ-102": [3.9]}
for group, scores in group_data.items():
    avg = sum(scores) / len(scores)
    ws3.append([group, round(avg, 2)])

# Сохраняем
wb.save("example5_multi_sheet.xlsx")
print("\nПример 5: Книга с 3 листами создана!")
