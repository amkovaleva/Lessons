# Монады в Haskell

Монады — одна из ключевых концепций Haskell. Они позволяют структурировать **вычисления с побочными эффектами** в чистой функциональной среде.

## Что такое монада?

Монада — это тип данных с тремя вещами:
1. **Конструктор типа** — `Maybe`, `IO`, `[]`, `Either e`
2. **return** — оборачивает значение
3. **bind (>>=)** — извлекает значение и применяет функцию

```haskell
-- Класс Monad
class Applicative m => Monad m where
  (>>=)  :: m a -> (a -> m b) -> m b
  (>>)   :: m a -> m b -> m b
  return :: a -> m a

-- Обратное связывание
(=<<) :: (a -> m b) -> m a -> m b
```

## Maybe — монада ошибок

```haskell
-- Maybe как монада
-- return = Just
-- (>>=) для Maybe:
-- Nothing  >>= f = Nothing
-- (Just x) >>= f = f x

-- import Text.Read (readMaybe)
-- import Control.Monad (guard)

-- Пример
parseAndValidate :: String -> Maybe Int
parseAndValidate s = do
  n <- readMaybe s  -- Maybe Int
  guard (n > 0)     -- Maybe ()
  return n          -- Maybe Int

-- Эквивалент через >>=
parseAndValidate' :: String -> Maybe Int
parseAndValidate' s =
  readMaybe s >>= \n ->
  guard (n > 0)     >>= \_ ->
  return n
```

## List — монада неопределённости

```haskell
-- List как монада (несколько результатов)
-- return x = [x]
-- [1,2,3] >>= f = concat (map f [1,2,3])

-- Непредсказуемые вычисления
pairs :: [(Int, Int)]
pairs = do
  x <- [1..5]
  y <- [1..5]
  return (x, y)
-- Все пары (1,1) до (5,5)

-- Фильтрация
pythagoreanTriples :: [(Int, Int, Int)]
pythagoreanTriples = do
  z <- [1..20]
  x <- [1..z]
  y <- [x..z]
  guard (x^2 + y^2 == z^2)
  return (x, y, z)
-- [(3,4,5),(6,8,10),(5,12,13),(9,12,15),(8,15,17),(12,16,20)]
```

## IO — монада побочных эффектов

```haskell
-- IO a — вычисление, возвращающее a с эффектами
-- return x = pure x (без эффектов)
-- (>>=) = последовательное выполнение

-- Простой IO
main :: IO ()
main = do
  putStrLn "What's your name?"
  name <- getLine
  putStrLn ("Hello, " ++ name ++ "!")

-- Несколько действий
greet :: IO ()
greet = do
  putStrLn "First name:"
  firstName <- getLine
  putStrLn "Last name:"
  lastName <- getLine
  putStrLn $ "Hello, " ++ firstName ++ " " ++ lastName ++ "!"

-- Синтаксис без do
greet' :: IO ()
greet' = putStrLn "First name:"
      >> getLine
      >>= \firstName ->
         putStrLn "Last name:"
      >> getLine
      >>= \lastName ->
         putStrLn $ "Hello, " ++ firstName ++ " " ++ lastName ++ "!"
```

## Functor, Applicative, Monad — иерархия

```haskell
-- Functor: <$> — применение функции в контексте
-- fmap (+1) (Just 5)  = Just 6
-- fmap (+1) [1,2,3]   = [2,3,4]

-- Applicative: <*> — применение функции в контексте
-- Just (+1) <*> Just 5  = Just 6
-- (+) <$> [1,2] <*> [3,4] = [4,5,5,6]

-- Monad: >>= — цепочка вычислений
-- Just 5 >>= \x -> Just (x + 1)  = Just 6
-- [1,2] >>= \x -> [x, x*10]      = [1,10,2,20]

-- Порядок мощности: Monad ⊇ Applicative ⊇ Functor
```

!!! tip "Подробный разбор"
    Пошаговое объяснение `Maybe`, `Functor`, `Applicative` и `Monad` с
    элементарными примерами, законами, типичными ошибками и задачами с
    решениями — в отдельной главе
    [«Functor, Applicative и Monad: подробный разбор»](functor_applicative_maybe.md).

## do-notation

```haskell
-- Базовый do-блок
main :: IO ()
main = do
  x <- getLine        -- извлекаем значение
  let y = read x + 1  -- обычное связывание
  putStrLn (show y)   -- без <-

-- Несколько извлечений
greet :: IO ()
greet = do
  firstName <- getLine
  lastName  <- getLine
  let fullName = firstName ++ " " ++ lastName
  putStrLn $ "Hello, " ++ fullName ++ "!"

-- Условие внутри do
safeDiv :: IO ()
safeDiv = do
  numerator   <- readLn
  denominator <- readLn
  if denominator == 0
    then putStrLn "Error: division by zero"
    else putStrLn $ show (numerator / denominator)

-- Цикл внутри do
countdown :: Int -> IO ()
countdown n = do
  when (n > 0) $ do
    putStrLn (show n)
    countdown (n - 1)
  putStrLn "Go!"
```

## Custom Monad — Writer

```haskell
-- Writer — вычисления с логированием
newtype Writer w a = Writer
  { runWriter :: (a, w)
  }

instance Monoid w => Functor (Writer w) where
  fmap f (Writer (a, w)) = Writer (f a, w)

instance Monoid w => Applicative (Writer w) where
  pure a = Writer (a, mempty)
  Writer (f, wf) <*> Writer (a, wa) =
    Writer (f a, wf <> wa)

instance Monoid w => Monad (Writer w) where
  return = pure
  Writer (a, w) >>= f =
    let (a', w') = runWriter (f a)
    in Writer (a', w <> w')

-- Пример
tell :: Monoid w => w -> Writer w ()
tell w = Writer ((), w)

addWithLog :: Int -> Writer [String] Int
addWithLog x = do
  tell ["Adding: " ++ show x]
  return x

result = do
  a <- addWithLog 5
  b <- addWithLog 3
  return (a + b)

-- runWriter result = (8, ["Adding: 5", "Adding: 3"])
```

## Custom Monad — State

```haskell
-- State — вычисления с изменяемым состоянием
newtype State s a = State
  { runState :: s -> (a, s)
  }

instance Functor (State s) where
  fmap f (State g) = State $ \s ->
    let (a, s') = g s
    in (f a, s')

instance Applicative (State s) where
  pure a = State $ \s -> (a, s)
  State gf <*> State ga = State $ \s ->
    let (f, s') = gf s
        (a, s'') = ga s'
    in (f a, s'')

instance Monad (State s) where
  return = pure
  State ma >>= f = State $ \s ->
    let (a, s') = ma s
    in runState (f a) s'

-- Пример: счётчик
type Counter = State Int ()

increment :: Counter
increment = State $ \n -> ((), n + 1)

countTo :: Int -> Counter
countTo 0 = return ()
countTo n = do
  increment
  countTo (n - 1)

-- runState (countTo 5) 0 = ((), 5)
```

## Custom Monad — Reader

```haskell
-- Reader — доступ к глобальному контексту
newtype Reader r a = Reader
  { runReader :: r -> a
  }

instance Functor (Reader r) where
  fmap f (Reader g) = Reader $ \r -> f (g r)

instance Applicative (Reader r) where
  pure a = Reader $ \_ -> a
  Reader gf <*> Reader ga = Reader $ \r ->
    gf r (ga r)

instance Monad (Reader r) where
  return = pure
  Reader ma >>= f = Reader $ \r ->
    runReader (f (ma r)) r

-- Пример: конфигурация
data Config = Config
  { configPort :: Int
  , configHost :: String
  }

getPort :: Reader Config Int
getPort = Reader (\c -> configPort c)

getHost :: Reader Config String
getHost = Reader (\c -> configHost c)

serverInfo :: Reader Config String
serverInfo = do
  host <- getHost
  port <- getPort
  return $ host ++ ":" ++ show port

-- runReader serverInfo (Config 8080 "localhost")
-- = "localhost:8080"
```

## Monad Transformers

```haskell
-- Для комбинирования монад
-- ExceptT, StateT, ReaderT, WriterT

-- Пример: State + IO
import Control.Monad.Trans.State

runGame :: StateT Int IO ()
runGame = do
  score <- get
  liftIO $ putStrLn $ "Current score: " ++ show score
  modify (+10)

-- liftIO поднимает IO в StateT
```

## Что дальше?

Перейдите к разделу [Мини-проекты](../09_projects/) для практики.

!!! tip "Подробнее о Maybe, Functor, Applicative и Monad"
    Если тема ещё не до конца понятна, разберите главу
    [«Functor, Applicative и Monad: подробный разбор»](functor_applicative_maybe.md):
    там элементарные примеры, пошаговые вычисления, законы и задачи с решениями.

---

[← Назад к оглавлению](../../index.md) | [→ Мини-проекты →](../09_projects/index.md)
