# Упражнения: Функции

## Упражнение 1: Каррирование

1. `multiplyBy :: Int -> Int -> Int` — умножение, затем `multiplyBy 5 :: Int -> Int`
2. `subtractFrom :: Int -> Int -> Int` — вычитание из первого аргумента
3. `applyTwice :: (a -> a) -> a -> a` — применить функцию дважды

## Упражнение 2: Частичное применение

1. `mapDouble :: [Int] -> [Int]` — удвоить каждый элемент (без явного списка)
2. `filterEven :: [Int] -> [Int]` — оставить только чётные
3. `prefixes :: String -> [String]` — все префиксы строки (используйте `take`)

## Упражнение 3: Композиция

1. `addThenDouble :: Int -> Int` — сложить и умножить на 2 (composition)
2. `negateThenSquare :: Int -> Int` — инвертировать и возвести в квадрат
3. `stringLength :: String -> Int` — длина строки (pointfree)

## Упражнение 4: Fold

1. `myAnd :: [Bool] -> Bool` — foldl, все ли True
2. `myOr :: [Bool] -> Bool` — foldr, есть ли True
3. `any' :: (a -> Bool) -> [a] -> Bool` — есть ли элемент, удовлетворяющий предикату
4. `dropWhile' :: (a -> Bool) -> [a] -> [a]` — отбросить элементы пока предикат истинен

## Упражнение 5: Lambda

1. `sortDescending :: Ord a => [a] -> [a]` — через sortOn (lambda)
2. `countBy :: (a -> Bool) -> [a] -> Int` — количество элементов по предикату
3. `zipWithMax :: [Int] -> [Int] -> [Int]` — максимум попарно

## Упражнение 6: Комбинирование

Создайте файл `function_challenges.hs`:

1. `palindromes :: [String] -> [String]` — оставить только палиндромы
2. `chunkBy :: Int -> [a] -> [[a]]` — разбить список на чанки по n
3. `transpose' :: [[a]] -> [[a]]` — транспонирование матрицы (без Data.List)

---

[← Назад к теории](index.md)
