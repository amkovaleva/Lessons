# Управление потоком в Haskell

В Haskell нет циклов `for` и `while` в привычном понимании. Управление потоком строится на **pattern matching**, **guards** и **рекурсии**.

## Pattern Matching

Pattern matching позволяет «декодировать» значения по их структуре:

```haskell
-- Распознавание констант
shouldIgo :: Bool -> String
shouldIgo True  = "Yes"
shouldIgo False = "No"

-- Распознавание кортежей
first :: (a, b, c) -> a
first (x, _, _) = x

-- Распознавание списков
isEmpty :: [a] -> Bool
isEmpty []     = True
isEmpty (_:_)  = False

-- Разбор списка на голову и хвост
head' :: [a] -> a
head' (x:_) = x

tail' :: [a] -> [a]
tail' (_:xs) = xs
```

## Guards

Guards позволяют проверять условия в стиле математических функций:

```haskell
absValue :: Int -> Int
absValue x
  | x >= 0    = x
  | otherwise = -x

-- Несколько условий
sign :: Int -> Int
sign x
  | x > 0     = 1
  | x == 0    = 0
  | x < 0     = -1

-- С паттерн-матчингом и guards вместе
myHead :: [a] -> Maybe a
myHead [] = Nothing
myHead (x:_) = Just x
```

## Case Expressions

`case` — это универсальный pattern matching:

```haskell
-- Аналог switch/case
describe :: Char -> String
describe c = case c of
  'a' -> "vowel 'a'"
  'e' -> "vowel 'e'"
  'i' -> "vowel 'i'"
  'o' -> "vowel 'o'"
  'u' -> "vowel 'u'"
  _   -> "consonant"

-- Pattern matching с именем
head' :: [a] -> a
head' xs = case xs of
  (x:_) -> x
  []    -> error "empty list"
```

## Рекурсия

Рекурсия — основной механизм итерации в Haskell:

```haskell
-- Факториал
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Сумма списка
sumList :: [Int] -> Int
sumList []     = 0
sumList (x:xs) = x + sumList xs

-- Проверка элемента в списке
contains :: Eq a => a -> [a] -> Bool
contains _ []     = False
contains y (x:xs)
  | y == x    = True
  | otherwise = contains y xs

-- Быстрая сортировка
quicksort :: Ord a => [a] -> [a]
quicksort []     = []
quicksort (x:xs) =
  quicksort smaller ++ [x] ++ quicksort larger
  where
    smaller = filter (<= x) xs
    larger  = filter (> x) xs
```

## List Comprehensions

Генераторы списков — мощный инструмент для трансформации:

```haskell
-- Базовый синтаксис
-- [ выражение | фильтры, генераторы ]

-- Квадраты чётных чисел от 1 до 20
squaresOfEvens :: [Int]
squaresOfEvens = [x^2 | x <- [1..20], even x]

-- С несколькими генераторами
pairs :: [(Int, Char)]
pairs = [(x, y) | x <- [1,2,3], y <- ['a','b']]
-- [(1,'a'),(1,'b'),(2,'a'),(2,'b'),(3,'a'),(3,'b')]

-- С фильтром
divisible :: [(Int, Int)]
divisible = [(x, y) | x <- [1..10], y <- [1..10], x `mod` y == 0]
```

## Where и Let

### Where — привязки в конце определения

```haskell
-- Площадь кольца
ringArea :: Double -> Double -> Double
ringArea outer inner
  | inner >= outer = error "inner must be smaller"
  | otherwise      = outerArea - innerArea
  where
    outerArea = pi * outer^2
    innerArea = pi * inner^2
```

### Let — локальные привязки

```haskell
-- В GHCi
> let x = 5; y = 10
> x + y  -- 15

-- В функции
circleCircumference :: Double -> Double
circleCircumference r =
  let diameter = r * 2
  in  pi * diameter
```

## Что дальше?

Перейдите к разделу [Функции](../04_functions/) для изучения каррирования и композиции.

---

[← Назад к оглавлению](../../index.md) | [→ Функции →](../04_functions/index.md)
