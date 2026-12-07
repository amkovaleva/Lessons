# Стандартная библиотека Haskell

## Data.List

Самый используемый модуль:

```haskell
import Data.List

-- Основные функции
intercalate :: String -> [String] -> String
intercalate ", " ["a", "b", "c"]  -- "a, b, c"

-- Разбиение
words :: String -> [String]
words "hello world foo"  -- ["hello","world","foo"]

unwords :: [String] -> String
unwords ["hello", "world"]  -- "hello world"

lines :: String -> [String]
lines "hello\nworld"  -- ["hello","world"]

unlines :: [String] -> String
unlines ["hello", "world"]  -- "hello\nworld"

-- Транспонирование
transpose :: [[a]] -> [[a]]
transpose [[1,2],[3,4]]  -- [[1,3],[2,4]]

-- Группировка
group :: Eq a => [a] -> [[a]]
group "aaabbc"  -- ["aaa","bb","c"]

nub :: Eq a => [a] -> [a]
nub [1,2,1,3,2,4]  -- [1,2,3,4]

-- Сортировка
sort :: Ord a => [a] -> [a]
sortBy :: (a -> a -> Ordering) -> [a] -> [a]
sortOn :: Ord b => (a -> b) -> [a] -> [a]

-- Перестановки
permutations :: [a] -> [[a]]
subsequences :: [a] -> [[a]]  -- все подпоследовательности (не combinations)

-- Индексы
elemIndex :: Eq a => a -> [a] -> Maybe Int
elemIndices :: Eq a => a -> [a] -> [Int]
findIndex :: (a -> Bool) -> [a] -> Maybe Int
```

## Data.Char

Работа с символами:

```haskell
import Data.Char

-- Преобразование
toUpper :: Char -> Char
toLower :: Char -> Char
digitToInt :: Char -> Int
intToDigit :: Int -> Char

-- Проверки
isAlpha :: Char -> Bool
isDigit :: Char -> Bool
isLower :: Char -> Bool
isUpper :: Char -> Bool
isSpace :: Char -> Bool

-- Преобразование строк
map toUpper "hello"  -- "HELLO"
map toLower "HELLO"  -- "hello"

-- Таблица ASCII
ord :: Char -> Int
chr :: Int -> Char
```

## Data.Maybe

Функции для работы с Maybe:

```haskell
import Data.Maybe

isJust :: Maybe a -> Bool
isNothing :: Maybe a -> Bool
fromJust :: Maybe a -> a
fromMaybe :: a -> Maybe a -> a
catMaybes :: [Maybe a] -> [a]
mapMaybe :: (a -> Maybe b) -> [a] -> [b]
listToMaybe :: [a] -> Maybe a
maybeToList :: Maybe a -> [a]
```

## Data.Either

Функции для работы с Either:

```haskell
import Data.Either

isLeft :: Either a b -> Bool
isRight :: Either a b -> Bool
lefts :: [Either a b] -> [a]
rights :: [Either a b] -> [b]
partitionEithers :: [Either a b] -> ([a], [b])
either :: (a -> c) -> (b -> c) -> Either a b -> c
```

## Data.Function

```haskell
import Data.Function

-- Композиция
(.) :: (b -> c) -> (a -> b) -> a -> c

-- Применение
($) :: (a -> b) -> a -> b

-- Flip
flip :: (a -> b -> c) -> b -> a -> c

-- Fix
fix :: (a -> a) -> a
```

## Data.Tuple

```haskell
import Data.Tuple

-- Работа с парами
fst :: (a, b) -> a
snd :: (a, b) -> b
swap :: (a, b) -> (b, a)
curry :: ((a, b) -> c) -> a -> b -> c
uncurry :: (a -> b -> c) -> (a, b) -> c

-- zip/unzip живут в Prelude (и Data.List), а не в Data.Tuple
-- zip :: [a] -> [b] -> [(a, b)]
-- zip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
-- unzip :: [(a, b)] -> ([a], [b])
-- unzip3 :: [(a, b, c)] -> ([a], [b], [c])
```

## Debugging

```haskell
-- Отладка (import Debug.Trace)
import Debug.Trace

trace :: String -> a -> a
traceShow :: Show a => a -> a -> a

-- Пример
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = trace ("fact " ++ show n) (n * factorial (n - 1))

-- print
print :: Show a => a -> IO ()
-- print x = putStrLn (show x)

-- show
show :: Show a => a -> String

-- read
read :: Read a => String -> a
```

## Что дальше?

Перейдите к разделу [Мини-проекты](../09_projects/) для практики.

---

[← Назад к оглавлению](../../index.md) | [→ Мини-проекты →](../09_projects/index.md)
