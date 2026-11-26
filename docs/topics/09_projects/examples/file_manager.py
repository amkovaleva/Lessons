"""
Пример 2: Менеджер файлов
Файл: file_manager.py
Описание: Простой менеджер файлов для организации данных.
"""

import os
import shutil
from datetime import datetime


def list_files(directory=".", show_hidden=False):
    """Список файлов в директории"""
    print(f"\n📂 Директория: {os.path.abspath(directory)}")
    print("-" * 50)

    for item in sorted(os.listdir(directory)):
        if not show_hidden and item.startswith("."):
            continue

        path = os.path.join(directory, item)
        modified = datetime.fromtimestamp(
            os.path.getmtime(path)
        ).strftime("%d.%m.%Y %H:%M")

        if os.path.isdir(path):
            print(f"📁 {item:<30} {modified}")
        else:
            size = os.path.getsize(path)
            print(f"📄 {item:<30} {size:>8} байт  {modified}")


def create_file(name, content=""):
    """Создание нового файла"""
    with open(name, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ Файл '{name}' создан ({len(content)} символов)")


def copy_file(src, dst):
    """Копирование файла"""
    try:
        shutil.copy2(src, dst)
        print(f"✅ '{src}' → '{dst}'")
    except FileNotFoundError:
        print(f"❌ Файл '{src}' не найден")


def delete_file(name):
    """Удаление файла"""
    if os.path.exists(name):
        os.remove(name)
        print(f"🗑️  Файл '{name}' удалён")
    else:
        print(f"❌ Файл '{name}' не найден")


def main():
    """Основная функция"""
    print("Менеджер файлов")
    print("1. Показать файлы")
    print("2. Создать файл")
    print("3. Копировать файл")
    print("4. Удалить файл")
    print("5. Выход\n")

    choice = input("Выбор: ").strip()

    if choice == "1":
        list_files()
    elif choice == "2":
        name = input("Имя файла: ")
        content = input("Содержимое: ")
        create_file(name, content)
    elif choice == "3":
        src = input("Откуда: ")
        dst = input("Куда: ")
        copy_file(src, dst)
    elif choice == "4":
        name = input("Файл для удаления: ")
        delete_file(name)


if __name__ == "__main__":
    main()
