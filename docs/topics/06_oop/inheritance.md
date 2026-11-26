# Наследование

## Базовое наследование

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):  # наследует Animal
    def speak(self):
        return f"{self.name} гавкает!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} мяукает!"


dog = Dog("Бобик")
cat = Cat("Мурка")
print(dog.speak())  # Бобик гавкает!
print(cat.speak())  # Мурка мяукает!
```

## super()

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Developer(Employee):
    def __init__(self, name, salary, languages):
        super().__init__(name, salary)  # вызов родительского
        self.languages = languages


dev = Developer("Алексей", 100000, ["Python", "SQL"])
print(dev.name)        # Алексей
print(dev.languages)   # ["Python", "SQL"]
```

## isinstance() и issubclass()

```python
class Animal:
    pass

class Dog(Animal):
    pass

dog = Dog()
print(isinstance(dog, Dog))      # True
print(isinstance(dog, Animal))   # True
print(issubclass(Dog, Animal))   # True
```

---

[← Классы и объекты](classes.md) | [Упражнения →](exercises.md)
