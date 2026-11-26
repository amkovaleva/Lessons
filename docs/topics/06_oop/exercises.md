# Упражнения: ООП

## Задание 1: Библиотека

Создайте классы Book и Library.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} — {self.author}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def find_by_author(self, author):
        return [b for b in self.books if author.lower() in b.author.lower()]

# Использование
lib = Library()
lib.add_book(Book("1984", "Оруэлл"))
lib.add_book(Book("Мастер и Маргарита", "Булгаков"))
lib.add_book(Book("Animal Farm", "Orwell"))

print(lib.find_by_author("orwell"))
```

</details>

## Задание 2: Банковский счёт

Создайте класс BankAccount с методами пополнения и списания.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Недостаточно средств"
        self.balance -= amount
        return self.balance

    def __str__(self):
        return f"Счёт {self.owner}: {self.balance} руб."
```

</details>

## Задание 3: Иерархия фигур

Создайте базовый класс Shape и наследников Circle, Rectangle.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
import math

class Shape:
    def area(self):
        pass

    def perimeter(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def area(self):
        return self.a * self.b

    def perimeter(self):
        return 2 * (self.a + self.b)
```

</details>

---

[← Наследование](inheritance.md) | [→ Ошибки →](../07_errors/exercises.md)
