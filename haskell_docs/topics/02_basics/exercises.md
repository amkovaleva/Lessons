# Упражнения: Основы Haskell

## Упражнение 1: Сигнатуры типов

Напишите функции с сигнатурами и реализациями:

1. `square :: Int -> Int` — возводит число в квадрат
2. `triple :: Int -> Int` — умножает на 3
3. `isNegative :: Int -> Bool` — проверяет отрицательность

## Упражнение 2: Списки

Создайте файл `list_ops.hs`:

1. `myHead :: [Int] -> Int` — возвращает первый элемент
2. `myLast :: [Int] -> Int` — возвращает последний элемент (через pattern matching)
3. `myLength :: [Int] -> Int` — возвращает длину списка (рекурсия)

## Упражнение 3: Генераторы списков

Напишите функции:

1. `squares :: Int -> [Int]` — квадраты от 1 до n
2. `evens :: Int -> [Int]` — чётные числа от 0 до n
3. `fizzBuzz :: [String]` — список ["1","2","Fizz",...,"FizzBuzz",...] до 100

## Упражнение 4: Pattern Matching

Реализуйте функции:

1. `boolToInt :: Bool -> Int` — True → 1, False → 0
2. `describeList :: [a] -> String` — "" → "empty", otherwise → "non-empty"
3. `sumThree :: (Int, Int, Int) -> Int` — сумма элементов кортежа

## Упражнение 5: Guards

Реализуйте:

1. `grade :: Int -> String` — 90+ → "A", 80+ → "B", 70+ → "C", 60+ → "D", иначе → "F"
2. `fib :: Int -> Int` — n-е число Фибоначчи (базовые случаи 0 и 1)

## Упражнение 6: Комбинирование

Создайте файл `exercises.hs` и реализуйте:

1. `maxThree :: Int -> Int -> Int -> Int` — максимум из трёх (guards или if-then-else)
2. `isVowel :: Char -> Bool` — гласная ли буква
3. `toRoman :: Int -> String` — перевод 1-10 в римские цифры (pattern matching)

---

[← Назад к теории](index.md)
