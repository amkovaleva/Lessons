"""
Пример 1: Классы и объекты
Файл: simple_class.py
Описание: Демонстрация создания классов и объектов.
"""


class Student:
    """Класс, представляющий студента"""

    def __init__(self, name, group):
        self.name = name
        self.group = group
        self.grades = []

    def add_grade(self, grade):
        """Добавление оценки"""
        if 1 <= grade <= 10:
            self.grades.append(grade)

    def average_grade(self):
        """Средний балл"""
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        avg = self.average_grade()
        return f"Студент: {self.name}, группа: {self.group}, средний балл: {avg:.2f}"


# Создание объектов
student1 = Student("Алексей", "ИТ-101")
student1.add_grade(5)
student1.add_grade(4)
student1.add_grade(5)

student2 = Student("Мария", "ИТ-101")
student2.add_grade(5)
student2.add_grade(5)
student2.add_grade(5)

print(student1)
print(student2)


class Book:
    """Класс книги"""

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"«{self.title}» — {self.author}"


book = Book("1984", "Джордж Оруэлл")
print(book)
