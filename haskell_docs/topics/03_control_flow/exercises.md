# Упражнения: Управление потоком

## Упражнение 1: Pattern Matching

Реализуйте функции:

1. `myAnd :: Bool -> Bool -> Bool` — через pattern matching (4 случая)
2. `myNot :: Bool -> Bool` — инверсия
3. `listLength :: [a] -> Int` — длина списка через рекурсию

## Упражнение 2: Guards

Реализуйте:

1. `collatz :: Int -> Int` — число шагов последовательности Коллатца до 1
2. `myMax :: Int -> Int -> Int` — максимум двух чисел (guards)
3. `countNegatives :: [Int] -> Int` — количество отрицательных (guards + рекурсия)

## Упражнение 3: Case Expressions

Реализуйте:

1. `vowelCount :: String -> Int` — количество гласных в строке
2. `myHeadSafe :: [a] -> Maybe a` — безопасный head (Nothing для пустого)
3. `myTailSafe :: [a] -> Maybe [a]` — безопасный tail

## Упражнение 4: List Comprehensions

Реализуйте:

1. `fizzBuzz100 :: [String]` — ["1","2","Fizz","4","Buzz",...,"FizzBuzz"] до 100
2. `pythagoreanTriples :: Int -> [(Int,Int,Int)]` — троицы Пифагора с гипотенузой ≤ n
3. `capitalize :: String -> String` — первая буква заглавная

## Упражнение 5: Where и Let

Реализуйте:

1. `bmiTell :: Double -> Double -> String` — BMI с where-привязками
2. `calcBmis :: [(Double,Double)] -> [Double]` — BMI для пары вес/рост (let в list comp)
3. `cylinder :: Double -> Double -> Double` — площадь поверхности цилиндра (where)

## Упражнение 6: Рекурсия

Реализуйте:

1. `replicate' :: Int -> a -> [a]` — n копий элемента
2. `take' :: Int -> [a] -> [a]` — первые n элементов (рекурсия)
3. `reverse' :: [a] -> [a]` — реверс списка
4. `repeat' :: a -> [a]` — бесконечный список (ленивость!)

---

[← Назад к теории](index.md)
