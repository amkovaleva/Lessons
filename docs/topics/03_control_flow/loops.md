# Циклы

## Цикл for

```python
# Перебор списка
fruits = ["яблоко", "банан", "вишня"]
for fruit in fruits:
    print(fruit)

# range() — последовательность чисел
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):    # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8
    print(i)
```

## Цикл while

```python
count = 0
while count < 5:
    print(f"Счётчик: {count}")
    count += 1
```

## break и continue

```python
# break — выход из цикла
for i in range(10):
    if i == 5:
        break
    print(i)  # 0, 1, 2, 3, 4

# continue — пропуск итерации
for i in range(5):
    if i == 2:
        continue
    print(i)  # 0, 1, 3, 4
```

## enumerate() и zip()

```python
# enumerate — индекс и значение
fruits = ["яблоко", "банан", "вишня"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# zip — перебор нескольких списков
names = ["Алекс", "Мария"]
ages = [25, 30]
for name, age in zip(names, ages):
    print(f"{name} — {age} лет")
```

---

[← Условные операторы](conditionals.md) | [Упражнения →](exercises.md)
