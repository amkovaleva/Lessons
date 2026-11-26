"""
Пример 3: *args и **kwargs
Файл: args_kwargs.py
Описание: Демонстрация неограниченного количества аргументов.
"""


def total(*args):
    """Сумма всех переданных чисел"""
    print(f"Получено аргументов: {len(args)}")
    print(f"Значения: {args}")
    return sum(args)


print(f"Сумма: {total(1, 2, 3)}")
print(f"Сумма: {total(10, 20, 30, 40, 50)}")


def create_profile(**kwargs):
    """Создание профиля пользователя"""
    print("Профиль пользователя:")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


create_profile(
    name="Алексей",
    age=25,
    city="Москва",
    language="Python"
)
