# Область видимости

## Global и local

```python
x = 10  # global переменная

def my_function():
    y = 5  # local переменная
    print(y)  # 5

my_function()
# print(y)  # Ошибка! y не видна здесь
print(x)  # 10 — global переменная доступна
```

## Ключевое слово global

```python
counter = 0

def increment():
    global counter
    counter += 1

increment()
print(counter)  # 1
```

## LEGB правило

Python ищет переменные в порядке:
1. **L**ocal — внутри функции
2. **E**nclosing — во внешней функции
3. **G**lobal — на уровне модуля
4. **B**uilt-in — встроенные имена

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)  # local

    inner()
    print(x)  # enclosing

outer()
print(x)  # global
```

---

[← Определения функций](definitions.md) | [Упражнения →](exercises.md)
