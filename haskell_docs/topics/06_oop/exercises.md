# Упражнения: Типы и классы типов

## Упражнение 1: Data — Enum

1. `Season` — тип с константами Spring, Summer, Autumn, Winter
2. `nextSeason :: Season -> Season` — следующий сезон
3. `isWarm :: Season -> Bool` — тёплый ли сезон

## Упражнение 2: Data — Конструкторы с данными

1. `data Shape` — Circle, Rectangle, Triangle (с основаниями и высотами)
2. `area :: Shape -> Double` — площадь фигуры
3. `perimeter :: Shape -> Double` — периметр (приблизительно для треугольника)

## Упражнение 3: Record Syntax

1. `data Product` — name, price, stock
2. `discount :: Double -> Product -> Product` — скидка n%
3. `inStock :: Product -> Bool` — есть ли на складе

## Упражнение 4: Newtype

1. `newtype Email` — обёртка для Email
2. `newtype Password` — обёртка для Password
3. `validateEmail :: Email -> Bool` — проверка email (простая)

## Упражнение 5: Type Classes

1. `data TrafficLight` — Red, Yellow, Green
2. `instance Show TrafficLight` — текстовое представление
3. `instance Eq TrafficLight` — сравнение
4. `nextLight :: TrafficLight -> TrafficLight` — следующий сигнал

## Упражнение 6: Functor

1. `data List a = Nil | Cons a (List a)` — связный список
2. `instance Functor List` — fmap для List
3. `instance Eq a => Eq (List a)` — сравнение List

## Упражнение 7: Дерево

1. `data BinaryTree a = Empty | Node a (BinaryTree a) (BinaryTree a)`
2. `instance Functor BinaryTree`
3. `insert :: Ord a => a -> BinaryTree a -> BinaryTree a`
4. `fromList :: Ord a => [a] -> BinaryTree a`

---

[← Назад к теории](index.md)
