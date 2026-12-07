# Чтение файлов

## Открытие файла

```python
# Базовое открытие
file = open("example.txt", "r", encoding="utf-8")
content = file.read()
file.close()
```

## Контекстный менеджер (рекомендуется)

```python
# Автоматически закрывает файл
with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

## Способы чтения

```python
# read() — весь файл
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()

# readlines() — список строк
with open("file.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Построчное чтение
with open("file.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

## Кодировка

```python
# Всегда указывайте encoding="utf-8" для русских файлов
with open("russian.txt", "r", encoding="utf-8") as f:
    text = f.read()
```

---

[← Работа с файлами](index.md) | [Запись файлов →](writing.md)
