"""
Пример 1: Калькулятор
Файл: calculator.py
Описание: Консольный калькулятор с историей вычислений.
"""


def calculate(a, b, operation):
    """Выполнение одной операции"""
    operations = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y if y != 0 else None,
    }

    if operation not in operations:
        return None, f"Неизвестная операция: {operation}"

    if operation == "/" and b == 0:
        return None, "Ошибка: деление на ноль"

    result = operations[operation](a, b)
    return result, None


def main():
    """Основная функция калькулятора"""
    history = []
    print("Консольный калькулятор")
    print("Операции: +, -, *, /")
    print("Введите 'quit' для выхода\n")

    while True:
        try:
            expr = input("Выражение: ").strip()
            if expr.lower() == "quit":
                break

            # Парсинг выражения
            parts = expr.split()
            if len(parts) != 3:
                print("Использование: число оператор число")
                continue

            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])

            result, error = calculate(a, b, op)

            if error:
                print(f"Ошибка: {error}")
            else:
                print(f"= {result}")
                history.append(f"{a} {op} {b} = {result}")

        except ValueError:
            print("Ошибка: введите корректные числа")

    # Показ истории
    if history:
        print("\n=== История вычислений ===")
        for entry in history:
            print(f"  {entry}")


if __name__ == "__main__":
    main()
