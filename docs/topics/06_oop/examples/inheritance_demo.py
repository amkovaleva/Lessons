"""
Пример 2: Наследование
Файл: inheritance_demo.py
Описание: Демонстрация наследования и super().
"""


class Animal:
    """Базовый класс животного"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        return "..."

    def __str__(self):
        return f"{self.__class__.__name__}: {self.name}, {self.age} лет"


class Dog(Animal):
    """Собака — наследник Animal"""

    def __init__(self, name, age, breed):
        super().__init__(name, age)  # вызов родительского __init__
        self.breed = breed

    def speak(self):
        return f"{self.name} гавкает!"


class Cat(Animal):
    """Кошка — наследник Animal"""

    def speak(self):
        return f"{self.name} мяукает!"


class Developer(Animal):
    """Разработчик — тоже животное? Шутка, но демонстрирует super()"""

    def __init__(self, name, age, language):
        super().__init__(name, age)
        self.language = language

    def speak(self):
        return f"{self.name} пишет код на {self.language}!"


# Использование
animals = [
    Dog("Бобик", 3, "Лабрадор"),
    Cat("Мурка", 5),
    Developer("Алексей", 25, "Python"),
]

for animal in animals:
    print(animal)
    print(f"  Звук: {animal.speak()}")
    print()

# isinstance
dog = Dog("Шарик", 2, "Овчарка")
print(f"Dog — это Animal: {isinstance(dog, Animal)}")
