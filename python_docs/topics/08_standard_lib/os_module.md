# Модуль os

Работа с операционной системой.

## Основные функции

```python
import os

# Текущая директория
print(os.getcwd())

# Создание директории
os.makedirs("dir/subdir", exist_ok=True)

# Список файлов
files = os.listdir(".")

# Проверка существования
print(os.path.exists("file.txt"))
print(os.path.isfile("file.txt"))
print(os.path.isdir("dir"))

# Полный путь
print(os.path.abspath("file.txt"))

# Разбиение пути
path, name = os.path.split("dir/file.txt")
name, ext = os.path.splitext("file.txt")
```

## os.path vs pathlib

```python
# pathlib (современный подход)
from pathlib import Path

p = Path("dir/file.txt")
print(p.parent)       # Родительская папка
print(p.stem)         # Имя без расширения
print(p.suffix)       # Расширение
print(p.exists())     # Существует?
print(p.read_text())  # Прочитать содержимое
```

---

[← Стандартная библиотека](index.md) | [Модуль sys →](sys_module.md)
