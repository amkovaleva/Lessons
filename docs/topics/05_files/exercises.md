# Упражнения: Работа с файлами

## Задание 1: Счётчик строк

Прочитайте файл и посчитайте количество строк, слов и символов.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
with open("example.txt", "r", encoding="utf-8") as f:
    content = f.read()

lines = content.split("\n")
words = content.split()
print(f"Строк: {len(lines)}")
print(f"Слов: {len(words)}")
print(f"Символов: {len(content)}")
```

</details>

## Задание 2: Копирование файла

Напишите программу для копирования одного файла в другой.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
with open("input.txt", "r", encoding="utf-8") as src:
    content = src.read()

with open("output.txt", "w", encoding="utf-8") as dst:
    dst.write(content)

print("Файл скопирован!")
```

</details>

## Задание 3: Журнал событий

Создайте программу, которая добавляет временные метки к записям.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
from datetime import datetime

message = input("Введите сообщение: ")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("journal.txt", "a", encoding="utf-8") as f:
    f.write(f"[{timestamp}] {message}\n")

print("Запись добавлена в журнал")
```

</details>

---

[← Запись файлов](writing.md) | [→ ООП →](../06_oop/exercises.md)
