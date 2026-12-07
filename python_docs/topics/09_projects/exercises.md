# Упражнения: Мини-проекты

## Задание 1: Калькулятор

Реализуйте консольный калькулятор.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
def calculator():
    history = []

    while True:
        print("\nКалькулятор (введите 'quit' для выхода)")
        try:
            expr = input("Выражение: ")
            if expr.lower() == 'quit':
                break

            result = eval(expr)
            print(f"= {result}")
            history.append(f"{expr} = {result}")

        except ZeroDivisionError:
            print("Ошибка: деление на ноль")
        except Exception as e:
            print(f"Ошибка: {e}")

    print("\nИстория:")
    for entry in history:
        print(f"  {entry}")

calculator()
```

</details>

## Задание 2: Менеджер файлов

Реализуйте простой менеджер файлов.

<details>
<summary>Показать решение</summary>

```python
# examples/solution.py
import os
import shutil

def list_files(directory="."):
    """Список файлов в директории"""
    print(f"\nФайлы в '{directory}':")
    for item in os.listdir(directory):
        path = os.path.join(directory, item)
        kind = "📁 " if os.path.isdir(path) else "📄 "
        print(f"  {kind}{item}")

def create_file(name, content=""):
    """Создание файла"""
    with open(name, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Файл '{name}' создан")

def delete_file(name):
    """Удаление файла"""
    if os.path.exists(name):
        os.remove(name)
        print(f"Файл '{name}' удалён")
    else:
        print(f"Файл '{name}' не найден")

# Использование
list_files()
create_file("test.txt", "Привет!")
delete_file("test.txt")
```

</details>

---

[← Менеджер файлов](file_manager.md) | [→ Excel →](../10_excel/index.md)
