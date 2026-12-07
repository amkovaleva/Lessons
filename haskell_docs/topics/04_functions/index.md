# Функции в Haskell

## Каррирование

В Haskell **все функции принимают один аргумент**. Множественные аргументы — это цепочка функций:

```haskell
-- Эти сигнатуры эквивалентны
add :: Int -> Int -> Int
-- add :: Int -> (Int -> Int)  -- add принимает Int, возвращает функцию Int -> Int

-- Частичное применение
addFive :: Int -> Int
addFive = add 5  -- фиксирует первый аргумент, ждёт второй

addFive 3  -- 8
addFive 10 -- 15
```

**Плюсы:**
- Легко создавать новые функции из существующих
- Композиция функций естественна

## Частичное применение

```haskell
-- map принимает (a -> b) -> [a] -> [b]
-- map (+1) [1,2,3] — частичное применение
map (+1) [1,2,3]  -- [2,3,4]

-- filter принимает (a -> Bool) -> [a] -> [a]
filter (>5) [1..10]  -- [6,7,8,9,10]

-- flip меняет порядок аргументов
divideBy :: Int -> Int -> Double
divideBy a b = fromIntegral a / fromIntegral b

divideBy 10 2  -- 5.0
flip divideBy 10 2  -- 0.2
```

## Точки (Pointfree стиль)

Функции можно писать без явных аргументов:

```haskell
-- С аргументом (pointful)
add' :: Int -> Int -> Int
add' x y = x + y

-- Точечный стиль (pointfree)
add'' :: Int -> Int -> Int
add'' = (+)

-- Пример
-- pointful
myMap :: [Int] -> [Int]
myMap xs = map (+1) xs

-- pointfree
myMap' :: [Int] -> [Int]
myMap' = map (+1)
```

## Композиция функций

Оператор `(.)` — основная композиция:

```haskell
-- (f . g) x = f (g x)
-- Композиция: сначала g, потом f

-- Несколько композиций
toUpperAndGreet :: String -> String
toUpperAndGreet = ("HELLO, " ++) . reverse . map toUpper

toUpperAndGreet "haskell"  -- "HELLO, LLEKSAH"

-- Композиция с несколькими аргументами
applyTwice :: (a -> a) -> a -> a
applyTwice f x = f (f x)

-- Композиция с операторами
negateAndSquare :: Int -> Int
negateAndSquare = (^2) . negate

negateAndSquare 5  -- 25
```

## Функции высшего порядка

Функции, принимающие другие функции как аргументы:

```haskell
-- map
map' :: (a -> b) -> [a] -> [b]
map' _ []     = []
map' f (x:xs) = f x : map' f xs

-- filter
filter' :: (a -> Bool) -> [a] -> [a]
filter' _ []     = []
filter' p (x:xs)
  | p x       = x : filter' p xs
  | otherwise = filter' p xs

-- fold (сворачивание)
foldl' :: (b -> a -> b) -> b -> [a] -> b
foldl' _ acc []     = acc
foldl' f acc (x:xs) = foldl' f (f acc x) xs

foldr' :: (a -> b -> b) -> b -> [a] -> b
foldr' _ acc []     = acc
foldr' f acc (x:xs) = f x (foldr' f acc xs)

-- Использование
sumList :: [Int] -> Int
sumList = foldl' (+) 0

productList :: [Int] -> Int
productList = foldl' (*) 1

-- reverse через foldl
reverse' :: [a] -> [a]
reverse' = foldl' (flip (:)) []
```

## Lambda-функции

Анонимные функции:

```haskell
-- Lambda-функция
map (\x -> x * 2) [1,2,3]  -- [2,4,6]

-- С несколькими аргументами
filter (\x -> x > 5) [1..10]  -- [6,7,8,9,10]

-- С fold
maximum' :: Ord a => [a] -> a
maximum' = foldl1 (\max x -> if x > max then x else max)

-- Пример с zip
zipWith' :: (a -> b -> c) -> [a] -> [b] -> [c]
zipWith' _ [] _         = []
zipWith' _ _ []         = []
zipWith' f (x:xs) (y:ys) = f x y : zipWith' f xs ys

zipWith' (+) [1,2,3] [4,5,6]  -- [5,7,9]
```

## Секции операторов

Операторы можно частично применять:

```haskell
-- Секция — оператор в скобках
(+1)  -- функция "добавить 1"
(*2)  -- функция "умножить на 2"

-- Использование
map (+1) [1,2,3]  -- [2,3,4]
filter (>5) [1..10]  -- [6,7,8,9,10]

-- Обратные секции
(/2)   -- делить на 2
(10/)  -- 10 делить на x
(5^)   -- 5 в степени x
```

## $ — оператор применения функции

Оператор `$` заменяет скобки:

```haskell
-- Без $
sum (map sqrt [1..100])

-- С $ — убирает внешние скобки
sum $ map sqrt [1..100]

-- С композицией
map ($ 3) [(4+), (*10), (^2), sqrt]
-- [7,30,9,1.732...]
```

## Что дальше?

Перейдите к разделу [Работа с файлами](../05_files/) для чтения и записи файлов.

---

[← Назад к оглавлению](../../index.md) | [→ Работа с файлами →](../05_files/index.md)
