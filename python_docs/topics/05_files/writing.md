# Запись файлов

## Режимы открытия

| Режим | Описание |
|-------|----------|
| `"r"` | Чтение (по умолчанию) |
| `"w"` | Запись (перезаписывает файл) |
| `"a"` | Добавление в конец |
| `"x"` | Создание нового (ошибка, если существует) |

## Запись в файл

```python
# Запись (перезаписывает)
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("Первая строка\n")
    f.write("Вторая строка\n")

# Добавление в конец
with open("output.txt", "a", encoding="utf-8") as f:
    f.write("Третья строка\n")
```

## Запись нескольких строк

```python
lines = ["Строка 1", "Строка 2", "Строка 3"]

with open("output.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

# Или со знаками переноса
with open("output.txt", "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")
```

## Работа с JSON

```python
import json

data = {"name": "Алексей", "age": 25}

# Запись JSON
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Чтение JSON
with open("data.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
```

---

[← Чтение файлов](reading.md) | [Упражнения →](exercises.md)
