# Учебные материалы по Haskell

Добро пожаловать в учебный проект по Haskell!

Здесь вы найдёте теоретические материалы и практические примеры кода по основным темам языка Haskell.

## Содержание

| # | Тема | Описание |
|---|------|----------|
| 1 | [Введение в Haskell](topics/01_intro/) | Что такое Haskell, установка, первый скрипт |
| 2 | [Основы Haskell](topics/02_basics/) | Переменные, типы данных, операторы |
| 3 | [Управление потоком](topics/03_control_flow/) | Guards, case, pattern matching |
| 4 | [Функции](topics/04_functions/) | Определение, каррирование, композиция |
| 5 | [Работа с файлами](topics/05_files/) | Чтение и запись файлов |
| 6 | [Типы и классы типов](topics/06_oop/) | newtype, type classes, generics |
| 7 | [Обработка ошибок](topics/07_errors/) | Maybe, Either, MonadError |
| 8 | [Стандартная библиотека](topics/08_standard_lib/) | Модули Data.List, Data.Char и другие |
| 9 | [Мини-проекты](topics/09_projects/) | Практические задачи |
| 10 | [Монады](topics/10_monads/) | Монады, Functor, Applicative, IO. [Подробный разбор Maybe, Functor, Applicative и Monad](topics/10_monads/functor_applicative_maybe.md) |

## Как пользоваться

1. Выберите интересующую тему из таблицы выше.
2. Прочитайте теоретический материал.
3. Разберите примеры кода, приведённые в тексте темы.
4. Выполните упражнения для закрепления.

## Запуск примеров

Сохраните пример в файл `example.hs` и запустите через `runhaskell`:

```powershell
runhaskell example.hs
```

Или откройте интерактивную среду GHCi:

```powershell
ghci
```

## Самостоятельные работы

В курсе есть [5 вариантов самостоятельных работ](assignments/index.md) с критериями оценки.
Готовые версии для печати доступны в разделе [«Варианты (PDF/HTML)»](assignments/variants.md).

---

[→ Введение в Haskell →](topics/01_intro/index.md)
