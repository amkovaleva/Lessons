# Решения практики: пять заданий

## Задание 1. Maybe: безопасный возраст

```haskell
import Control.Monad (guard)
import Text.Read (readMaybe)

parseAge :: String -> Maybe Int
parseAge s = do
  n <- readMaybe s
  guard (n >= 0 && n <= 120)
  return n

main :: IO ()
main = do
  s <- getLine
  case parseAge s of
    Nothing -> putStrLn "Некорректный возраст"
    Just n  -> putStrLn ("Возраст: " ++ show n)
```

`readMaybe` возвращает `Maybe Int`. Если строка не является числом, `do`
сразу даёт `Nothing`. Если число разобралось, `guard` проверяет диапазон:
при `False` цепочка тоже обрывается.

```text
ghci> parseAge "25"
Just 25
ghci> parseAge "120"
Just 120
ghci> parseAge "121"
Nothing
ghci> parseAge "-3"
Nothing
ghci> parseAge "abc"
Nothing

ghci> main
25
Возраст: 25
```

## Задание 2. Функтор: преобразование результата IO

```haskell
import Data.Char (toUpper)

lineLength :: IO Int
lineLength = length <$> getLine

shout :: IO String
shout = fmap ((++ "!") . map toUpper) getLine

ignored :: IO Int
ignored = 0 <$ getLine

main :: IO ()
main = do
  n <- lineLength
  s <- shout
  k <- ignored
  print n
  putStrLn s
  print k
```

`fmap` и `<$>` меняют результат действия, не меняя сам эффект чтения.
Оператор `<$` выполняет `getLine`, но заменяет результат на `0`.

```text
ghci> lineLength
hello
5

ghci> shout
hello
"HELLO!"

ghci> ignored
hello
0
```

## Задание 3. Applicative: сумма двух чисел

```haskell
sumTwo :: IO Int
sumTwo =
  (+) <$> (putStr "First: " *> readLn)
      <*> (putStr "Second: " *> readLn)

main :: IO ()
main = sumTwo >>= print
```

`putStr ... *> readLn` печатает приглашение и читает число. `<$>` и `<*>`
соединяют два независимых действия: оба `readLn` выполняются слева направо,
а их результаты складываются.

```text
ghci> sumTwo >>= print
First: 20
Second: 22
42
```

## Задание 4. Монада: доступ по возрасту

```haskell
checkAccess :: IO ()
checkAccess = do
  putStr "Age: "
  age <- readLn :: IO Int
  if age >= 18
    then do
      putStr "Name: "
      name <- getLine
      putStrLn ("Welcome, " ++ name ++ "!")
    else putStrLn "Access denied"

main :: IO ()
main = checkAccess
```

Здесь второе действие зависит от результата первого: `getLine` для имени
выполняется только в `then`-ветке. Для такой зависимости нужен `>>=` или
`do`-блок.

```text
ghci> checkAccess
Age: 20
Name: Anna
Welcome, Anna!

ghci> checkAccess
Age: 15
Access denied
```

## Задание 5. State: робот на сетке

```haskell
import Control.Monad.State

type Position = (Int, Int)

move :: Char -> State Position ()
move 'R' = modify (\(x, y) -> (x + 1, y))
move 'L' = modify (\(x, y) -> (x - 1, y))
move 'U' = modify (\(x, y) -> (x, y + 1))
move 'D' = modify (\(x, y) -> (x, y - 1))
move _   = return ()

walk :: String -> Position
walk commands = execState (mapM_ move commands) (0, 0)

main :: IO ()
main = print (walk "RULR")
```

`modify` обновляет состояние-пару, а `execState` запускает вычисление с
начальной позицией `(0, 0)` и возвращает только итоговое состояние.
Неизвестные команды обрабатываются шаблоном `move _` и ничего не меняют.

```text
ghci> walk "RRU"
(2,1)
ghci> walk "LLD"
(-2,-1)
ghci> walk "RULR"
(1,1)
```

---

[← К теории](index.md)
