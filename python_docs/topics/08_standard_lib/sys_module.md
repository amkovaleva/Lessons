# Модуль sys

Доступ к переменным и функциям интерпретатора.

## Основные возможности

```python
import sys

# Версия Python
print(sys.version)

# Аргументы командной строки
# python script.py arg1 arg2
print(sys.argv)  # ["script.py", "arg1", "arg2"]

# Вывод в stderr
sys.stderr.write("Это ошибка\n")

# Выход из программы
# sys.exit(0)  # успешный выход
```

## sys.argv — аргументы командной строки

```python
import sys

# python calculator.py add 10 5
if len(sys.argv) < 4:
    print("Использование: script.py operation a b")
    sys.exit(1)

operation = sys.argv[1]
a = float(sys.argv[2])
b = float(sys.argv[3])

if operation == "add":
    print(a + b)
elif operation == "sub":
    print(a - b)
```

## Другие полезные модули

| Модуль | Описание |
|--------|----------|
| `datetime` | Работа с датами и временем |
| `json` | Чтение/запись JSON |
| `math` | Математические функции |
| `random` | Генерация случайных чисел |
| `collections` | Специальные типы данных |
| `re` | Регулярные выражения |

---

[← Модуль os](os_module.md) | [Упражнения →](exercises.md)
