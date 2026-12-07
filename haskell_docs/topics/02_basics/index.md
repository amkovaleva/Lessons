# Основы Haskell

## Переменные и связывание

В Haskell переменные **неизменяемы**. Связывание (binding) — это создание имени для значения:

```haskell
-- Простое связывание
-- (имя pi уже занято в Prelude, поэтому используем myPi)
myPi :: Double
myPi = 3.141592653589793

-- Несколько связываний
radius :: Double
radius = 5.0

area :: Double
area = myPi * radius ^ 2
```

## Базовые типы

### Числовые типы

| Тип | Описание | Диапазон |
|-----|----------|----------|
| `Int` | Фиксированная точность | Зависит от платформы (на 64-битной: -2^63 .. 2^63-1) |
| `Integer` | Неограниченная точность | Любое целое |
| `Float` | Одинарная точность | ~7 значащих цифр |
| `Double` | Двойная точность | ~15 значащих цифр |

```haskell
x :: Int
x = 42

y :: Integer
y = 123456789012345678901234567890

z :: Double
z = 3.14159
```

### Логический тип

```haskell
isTrue :: Bool
isTrue = True

isFalse :: Bool
isFalse = False

-- Операторы
-- && (and), || (or), not
```

### Символы и строки

```haskell
letter :: Char
letter = 'A'

greeting :: String
greeting = "Hello, Haskell!"

-- String = [Char]
```

## Сигнатуры типов

Каждая функция должна иметь понятную сигнатуру типа:

```haskell
-- Сигнатура: имя :: ТипАргумента -> ТипРезультата
add :: Int -> Int -> Int
add x y = x + y

-- Множественные аргументы разделяются стрелкой
-- add :: Int -> (Int -> Int) — это каррированная функция
```

## Операторы

### Арифметические

```haskell
(+), (-), (*) :: Num a => a -> a -> a
(^) :: (Num a, Integral b) => a -> b -> a
(/) :: Fractional a => a -> a -> a
mod, div :: Integral a => a -> a -> a
negate :: Num a => a -> a  -- унарный минус
```

### Сравнения

```haskell
(==), (/=) :: Eq a => a -> a -> Bool
(<), (>), (<=), (>=) :: Ord a => a -> a -> Bool
```

### Конкатенация строк

```haskell
(++) :: [a] -> [a] -> [a]
"Hello, " ++ "Haskell!"  -- "Hello, Haskell!"
```

## Списки

Списки — основная структура данных в Haskell:

```haskell
-- Создание списков
numbers :: [Int]
numbers = [1, 2, 3, 4, 5]

-- Генераторы списков (list comprehensions)
evens :: [Int]
evens = [x | x <- [1..10], even x]  -- [2,4,6,8,10]

-- Конкатенация
combined :: [Int]
combined = [1,2,3] ++ [4,5,6]  -- [1,2,3,4,5,6]

-- cons-оператор
prepended :: [Int]
prepended = 0 : numbers  -- [0,1,2,3,4,5]
```

## Функции

### Определение

```haskell
-- Функция с одним аргументом
double :: Int -> Int
double x = x * 2

-- Функция с несколькими аргументами
greet :: String -> String
greet name = "Hello, " ++ name ++ "!"
```

### Pattern Matching

```haskell
-- Паттерн-матчинг в аргументах
isZero :: Int -> Bool
isZero 0 = True
isZero _ = False

-- Разбор списков
head' :: [a] -> a
head' (x:_) = x

last' :: [a] -> a
last' [x] = x
last' (_:xs) = last' xs
```

### Guards

```haskell
classify :: Int -> String
classify x
  | x > 0     = "positive"
  | x < 0     = "negative"
  | otherwise = "zero"
```

## Что дальше?

Перейдите к разделу [Управление потоком](../03_control_flow/) для изучения case, guards и pattern matching.

---

[← Назад к оглавлению](../../index.md) | [→ Управление потоком →](../03_control_flow/index.md)
