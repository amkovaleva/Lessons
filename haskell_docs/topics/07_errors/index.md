# Обработка ошибок в Haskell

В Haskell есть исключения (`Control.Exception`: `try`, `catch`, `handle`) и функция `null :: [a] -> Bool`, но для **ожидаемых** ошибок принято использовать типы `Maybe` и `Either`: они делают ошибку явной в сигнатуре функции.

## Maybe — значение может отсутствовать

```haskell
-- Maybe a = Just a | Nothing
data Maybe a = Nothing | Just a

-- Безопасный head
safeHead :: [a] -> Maybe a
safeHead []     = Nothing
safeHead (x:_)  = Just x

-- Безопасное деление
safeDiv :: Double -> Double -> Maybe Double
safeDiv _ 0 = Nothing
safeDiv x y = Just (x / y)

-- Безопасный lookup
safeLookup :: Eq k => k -> [(k, v)] -> Maybe v
safeLookup _ []     = Nothing
safeLookup key ((k, v):rest)
  | k == key  = Just v
  | otherwise = safeLookup key rest
```

## Pattern Matching с Maybe

```haskell
-- Разбор Maybe
describe :: Maybe String -> String
describe Nothing    = "No value"
describe (Just val) = "Value: " ++ val

-- Числа
toInt :: Maybe Int -> Int
toInt Nothing  = 0
toInt (Just n) = n

-- Функции
applyIfJust :: (a -> b) -> Maybe a -> Maybe b
applyIfJust _ Nothing  = Nothing
applyIfJust f (Just x) = Just (f x)
-- Это fmap для Maybe!
```

## Maybe — стандартные функции

```haskell
-- В реальном коде эти функции импортируются из Data.Maybe:
-- import Data.Maybe (catMaybes, fromMaybe, isJust, isNothing, mapMaybe)
-- Ниже показано, как они устроены.

-- mapMaybe :: (a -> Maybe b) -> [a] -> [b]

-- fromMaybe — значение по умолчанию
fromMaybe :: a -> Maybe a -> a
fromMaybe def Nothing  = def
fromMaybe _ (Just x)   = x

-- isJust, isNothing
isJust :: Maybe a -> Bool
isJust (Just _) = True
isJust Nothing  = False

isNothing :: Maybe a -> Bool
isNothing = not . isJust

-- catMaybes — убрать Nothing из списка
catMaybes :: [Maybe a] -> [a]
catMaybes = mapMaybe id
```

## Either — ошибка или результат

```haskell
-- Either a b = Left a | Right b
-- Left — ошибка, Right — успех
data Either a b = Left a | Right b

-- Деление с сообщением об ошибке
safeDiv' :: Double -> Double -> Either String Double
safeDiv _ 0 = Left "Division by zero"
safeDiv x y = Right (x / y)

-- Парсинг с ошибкой
parseInt :: String -> Either String Int
parseInt s = case reads s of
  [(n, "")] -> Right n
  _         -> Left ("Cannot parse: " ++ s)
```

## Either — обработка ошибок

```haskell
-- Разбор Either
describeResult :: Either String Int -> String
describeResult (Left err)  = "Error: " ++ err
describeResult (Right val) = "Result: " ++ show val

-- fromEither — выбрасывает ошибку Left
fromEither :: Either String a -> a
fromEither (Left err)  = error err
fromEither (Right val) = val

-- mapEither — map над Right
mapEither :: (b -> c) -> Either a b -> Either a c
mapEither _ (Left err)  = Left err
mapEither f (Right val) = Right (f val)
```

## Chain with Maybe и Either

```haskell
-- do-notation для Maybe
-- import Text.Read (readMaybe)
-- import Control.Monad (guard)
parseAndValidate :: String -> Maybe Int
parseAndValidate s = do
  n <- readMaybe s   -- readMaybe :: Read a => String -> Maybe a
  guard (n >= 0)     -- guard :: Bool -> Maybe ()
  return n

-- Chain с Either
process :: String -> Either String String
process s = do
  n <- parseInt s
  if n > 0
    then return ("Number: " ++ show n)
    else Left "Number must be positive"

-- Sequence of operations
step1 :: Int -> Maybe Int
step1 x = if x > 0 then Just (x * 2) else Nothing

step2 :: Int -> Maybe Int
step2 x = if x < 100 then Just (x + 10) else Nothing

step3 :: Int -> Maybe Int
step3 x = if x > 5 then Just (x `div` 2) else Nothing

chain :: Int -> Maybe Int
chain x = do
  a <- step1 x
  b <- step2 a
  step3 b

-- chain 3 = Just 8
-- chain 50 = Nothing (step2 fails)
```

## Error Monad

```haskell
-- ExceptT — трансформер ошибок из Control.Monad.Except.
-- В mtl 2.x старые ErrorT и класс Error удалены.
-- import Control.Monad.Except

-- Пример с ExceptT
-- newtype ErrorMessage = ErrorMessage String

-- runExceptT :: ExceptT ErrorMessage IO a -> IO (Either ErrorMessage a)

-- Свои ошибки описываются через класс MonadError:
-- throwError :: e -> m a
-- catchError :: m a -> (e -> m a) -> m a
```

## Что дальше?

Перейдите к разделу [Стандартная библиотека](../08_standard_lib/) для изучения полезных модулей.

---

[← Назад к оглавлению](../../index.md) | [→ Стандартная библиотека →](../08_standard_lib/index.md)
