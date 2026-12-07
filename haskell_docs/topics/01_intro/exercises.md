# Упражнения: Введение в Haskell

## Упражнение 1: Проверка установки

Создайте файл `check_version.hs` и проверьте, что GHC установлен:

```haskell
module Main where

main :: IO ()
main = do
  putStrLn "Haskell installed and working!"
```

Запустите: `runhaskell check_version.hs`

## Упражнение 2: Первый модуль

Создайте файл `math_ops.hs` с функцией сложения двух чисел:

```haskell
module MathOps where

add :: Int -> Int -> Int
add x y = x + y
```

Запустите через `ghci`:

```powershell
ghci math_ops.hs
> :load math_ops.hs
> add 3 5
```

## Упражнение 3: Сигнатуры типов

Напишите функции с сигнатурами типов:

1. `multiply` — умножение двух `Int`
2. `isPositive` — проверяет, положительно ли число (`Int -> Bool`)
3. `toUpperChar` — переводит символ в верхний регистр (`Char -> Char`)

## Упражнение 4: Лень в действии

Попробуйте в GHCi:

```haskell
> let ones = 1 : ones
> take 10 ones
```

Что выведет `head ones`? А `sum (take 5 ones)`?

## Упражнение 5: Бесконечные последовательности

Создайте файл `sequences.hs`:

```haskell
module Main where

-- Бесконечная последовательность чётных чисел
evens = [2, 4..]

-- Квадраты натуральных чисел
squares = [x^2 | x <- [1..]]

main :: IO ()
main = do
  putStrLn "Первые 5 чётных:"
  print (take 5 evens)
  putStrLn "Первые 5 квадратов:"
  print (take 5 squares)
```

## Упражнение 6: Иммутабельность

Попробуйте в GHCi:

```haskell
> let x = 10
> let y = x + 5
-- Попробуйте изменить x — что произойдёт?
```

---

[← Назад к теории](index.md)
