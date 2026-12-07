# Классы и объекты

## Базовый синтаксис

```python
class Dog:
    """Класс, представляющий собаку"""

    def __init__(self, name, age):
        # Инициализация объекта
        self.name = name  # атрибут
        self.age = age

    def bark(self):
        # Метод объекта
        return f"{self.name} гавкает!"

    def __str__(self):
        return f"Собака: {self.name}, {self.age} лет"


# Создание объекта
dog = Dog("Бобик", 3)
print(dog.bark())  # Бобик гавкает!
print(dog)         # Собака: Бобик, 3 лет
```

## Атрибуты

```python
class Student:
    def __init__(self, name, grade=0):
        self.name = name
        self.grade = grade
        self.subjects = []  # список

    def add_subject(self, subject):
        self.subjects.append(subject)

    def study(self, subject):
        self.add_subject(subject)
        self.grade += 1

# Использование
student = Student("Мария")
student.study("Python")
student.study("Математика")
print(student.subjects)  # ["Python", "Математика"]
```

## Магические методы

| Метод | Описание |
|-------|----------|
| `__init__` | Конструктор |
| `__str__` | Строковое представление |
| `__repr__` | Представление для разработчика |
| `__len__` | Длина объекта |
| `__getitem__` | Доступ по индексу |
| `__add__` | Оператор + |

---

[← Объектно-ориентированное программирование](index.md) | [Наследование →](inheritance.md)
