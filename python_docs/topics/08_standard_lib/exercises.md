# Упражнения: Стандартная библиотека

## Задание 1: Анализ файлов

Напишите скрипт, который анализирует файлы в директории.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
import os

directory = "."
for filename in os.listdir(directory):
    filepath = os.path.join(directory, filename)
    if os.path.isfile(filepath):
        size = os.path.getsize(filepath)
        print(f"{filename}: {size} байт")
```

</details>

## Задание 2: Генератор паролей

Используйте модуль random для генерации случайных паролей.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
import random
import string

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(chars) for _ in range(length))

print(generate_password(16))
```

</details>

---

[← Модуль sys](sys_module.md) | [→ Проекты →](../09_projects/exercises.md)
