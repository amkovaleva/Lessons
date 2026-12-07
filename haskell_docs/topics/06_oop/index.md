# Типы и классы типов в Haskell

Haskell не имеет классов в традиционном ООП-смысле. Вместо этого используется **система типов**: `data`, `newtype`, `type` и **type classes**.

## Data — пользовательские типы данных

### Enum-типы (константы)

```haskell
-- Перечисление
data Day = Mon | Tue | Wed | Thu | Fri | Sat | Sun
  deriving (Show, Eq)

-- Использование
tomorrow :: Day -> Day
tomorrow Mon = Tue
tomorrow Tue = Wed
tomorrow Wed = Thu
tomorrow Thu = Fri
tomorrow Fri = Sat
tomorrow Sat = Sun
tomorrow Sun = Mon
```

### Типы с данными (конструкторы с аргументами)

```haskell
-- Одна строка
data Shape = Circle Double
             | Rectangle Double Double
  deriving (Show)

-- Площадь
area :: Shape -> Double
area (Circle r)      = pi * r ^ 2
area (Rectangle w h) = w * h

-- Несколько конструкторов с полями
data Person = Person
  { name    :: String
  , age     :: Int
  , email   :: Maybe String
  } deriving (Show)

-- Создание
alice :: Person
alice = Person
  { name = "Alice"
  , age = 30
  , email = Just "alice@example.com"
  }

-- Доступ к полям
getName :: Person -> String
getName = name
```

### Record syntax

```haskell
data Vector a = Vector
  { xCoord :: !a
  , yCoord :: !a
  , zCoord :: !a
  } deriving (Show)

-- Создание
v :: Vector Double
v = Vector { xCoord = 1.0, yCoord = 2.0, zCoord = 3.0 }

-- Обновление полей
moved :: Vector Double -> Vector Double
moved v = v { xCoord = xCoord v + 10 }
```

## Newtype — новый тип

`newtype` создаёт обёртку вокруг существующего типа (нулевые накладные расходы):

```haskell
-- Обёртка для семантики
newtype Name = Name String

newtype Age = Age Int
  deriving (Show)

-- Нельзя перепутать
greet :: Name -> String
greet (Name n) = "Hello, " ++ n

-- compile error: greet (Age 30)

-- instance для newtype
instance Show Name where
  show (Name s) = "Name \"" ++ s ++ "\""
```

## Type — алиасы типов

```haskell
-- Простой алиас
type FullName = String
type Email = String
type Address = String

data Company = Company
  { companyName    :: FullName
  , companyEmail   :: Email
  , companyAddress :: Address
  } deriving (Show)

-- type не создаёт новый тип — это просто псевдоним
```

## Type Classes — интерфейсы

Type class — контейнер возможностей (аналог интерфейсов в ООП):

```haskell
-- Класс Eq — сравнение на равенство
-- instance Eq Bool
-- instance Eq Int
-- instance Eq a => Eq [a]

-- Класс Show — преобразование в строку
-- instance Show Int
-- instance Show String
-- instance (Show a, Show b) => Show (a, b)

-- Класс Ord — упорядочивание
-- instance Ord Int
-- instance Ord a => Ord [a]

-- Класс Num — числовые операции
-- instance Num Int
-- instance Num Integer
-- instance Num Double

-- Класс Functor — map над контейнером
-- instance Functor []
-- instance Functor Maybe

-- Класс Monad — последовательные вычисления
-- instance Monad []
-- instance Monad IO
-- instance Monad Maybe
```

## Создание собственных instance

```haskell
-- import Data.List (sort)

-- Тип
data Color = Red | Green | Blue
  deriving (Eq)

-- Instance Show
instance Show Color where
  show Red   = "🔴"
  show Green = "🟢"
  show Blue  = "🔵"

-- Instance Ord
instance Ord Color where
  compare Red   Red   = EQ
  compare Green Green = EQ
  compare Blue  Blue  = EQ
  compare Red   _     = LT
  compare Green Blue  = LT
  compare _     _     = GT

-- Использование
main :: IO ()
main = do
  print [Red, Green, Blue]  -- [🔴,🟢,🔵]
  print (Red < Green)       -- True (Red объявлен раньше Green)
  print (sort [Blue, Red, Green])  -- [🔴,🟢,🔵]
```

## Deriving — автоматические instance

```haskell
-- Автоматическая генерация instance
data Point = Point Double Double
  deriving (Show, Eq, Ord, Read)

-- Эквивалент ручного написания
-- instance Show Point where ...
-- instance Eq Point where ...
-- instance Ord Point where ...
-- instance Read Point where ...

-- Создание
p :: Point
p = Point 1.0 2.0

-- Конвертация в строку
str :: String
str = show p  -- "Point 1.0 2.0"

-- Конвертация из строки
-- import Text.Read (readMaybe)
parsed :: Maybe Point
parsed = readMaybe "Point 3.0 4.0"
```

## Generic Programming

```haskell
-- Типы с параметрами
data Tree a = Leaf a
              | Branch (Tree a) (Tree a)
  deriving (Show)

-- Дерево целых чисел
intTree :: Tree Int
intTree = Branch (Leaf 1) (Branch (Leaf 2) (Leaf 3))

-- Дерево строк
stringTree :: Tree String
stringTree = Branch (Leaf "hello") (Leaf "world")

-- Instance Functor
instance Functor Tree where
  fmap f (Leaf x)     = Leaf (f x)
  fmap f (Branch l r) = Branch (fmap f l) (fmap f r)

-- fmap (+1) intTree = Branch (Leaf 2) (Branch (Leaf 3) (Leaf 4))
```

## Что дальше?

Перейдите к разделу [Обработка ошибок](../07_errors/) для изучения Maybe и Either.

---

[← Назад к оглавлению](../../index.md) | [→ Обработка ошибок →](../07_errors/index.md)
