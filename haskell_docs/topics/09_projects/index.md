# Мини-проекты

## Проект 1: To-Do List CLI

Консольное приложение для управления списком задач:

```haskell
module Main where

import Data.List (intercalate)

data Task = Task
  { taskName    :: String
  , taskDone    :: Bool
  } deriving (Show)

type TodoList = [Task]

-- CRUD операции
addTask :: String -> TodoList -> TodoList
addTask name = (++ [Task name False])

completeTask :: Int -> TodoList -> Maybe TodoList
completeTask _ [] = Nothing
completeTask 0 (t:ts) = Just (t { taskDone = True } : ts)
completeTask n (t:ts) = (t:) <$> completeTask (n-1) ts

listTasks :: TodoList -> String
listTasks tasks =
  let numbered = zipWith (\i t -> show i ++ ". " ++ taskName t ++ status t) [1..] tasks
      status t = if taskDone t then " ✓" else " ✗"
  in intercalate "\n" numbered

main :: IO ()
main = do
  putStrLn "To-Do List"
  putStrLn "Commands: add <task>, complete <n>, list, quit"
```

## Проект 2: Калькулятор

Выражения с приоритетами операций:

```haskell
module Calculator where

import Text.Read (readMaybe)

-- AST выражений
data Expr
  = Number Double
  | Add Expr Expr
  | Subtract Expr Expr
  | Multiply Expr Expr
  | Divide Expr Expr
  deriving (Show)

-- Парсер (упрощённый)
parseExpr :: String -> Maybe Expr
parseExpr s = case words s of
  [a, "+", b] -> Add <$> parseNumber a <*> parseNumber b
  [a, "-", b] -> Subtract <$> parseNumber a <*> parseNumber b
  [a, "*", b] -> Multiply <$> parseNumber a <*> parseNumber b
  [a, "/", b] -> Divide <$> parseNumber a <*> parseNumber b
  _ -> Nothing

parseNumber :: String -> Maybe Expr
parseNumber s = Number <$> readMaybe s

-- Вычисление
eval :: Expr -> Maybe Double
eval (Number n)   = Just n
eval (Add a b)    = (+) <$> eval a <*> eval b
eval (Subtract a b) = (-) <$> eval a <*> eval b
eval (Multiply a b) = (*) <$> eval a <*> eval b
eval (Divide a b) = do
  db <- eval b
  if db == 0 then Nothing
  else (/) <$> eval a <*> Just db
```

## Проект 3: Анализатор логов

Парсинг и анализ log-файлов:

```haskell
module LogAnalyzer where

import Data.List (groupBy, sortBy)
import Data.Ord (comparing)

data LogEntry
  = LogEntry
  { logTime   :: String
  , logLevel  :: String
  , logMessage :: String
  } deriving (Show)

-- Парсинг строки лога
parseLogLine :: String -> Maybe LogEntry
parseLogLine line = case words line of
  [time, level, msg] -> Just (LogEntry time level msg)
  _ -> Nothing

-- Группировка по уровню
groupByLevel :: [LogEntry] -> [(String, [LogEntry])]
groupByLevel = map (\g -> (logLevel (head g), g))
             . groupBy (\a b -> logLevel a == logLevel b)
             . sortBy (comparing logLevel)

-- Статистика
logStats :: [LogEntry] -> (Int, Int, Int, Int)
logStats logs =
  ( errorCount
  , warnCount
  , infoCount
  , total
  )
  where
    errorCount = length $ filter (\l -> logLevel l == "ERROR") logs
    warnCount  = length $ filter (\l -> logLevel l == "WARN") logs
    infoCount  = length $ filter (\l -> logLevel l == "INFO") logs
    total      = length logs
```

## Проект 4: Шифр Цезаря

Шифрование и расшифровка текста:

```haskell
module Caesar where

import Data.Char (ord, chr, isAlpha, toUpper)

shiftChar :: Int -> Char -> Char
shiftChar n c
  | isAlpha c = chr (base + (ord upper - base + n) `mod` 26)
  | otherwise = c
  where
    upper = toUpper c
    base = ord 'A'

encode :: Int -> String -> String
encode n = map (shiftChar n)

decode :: Int -> String -> String
decode n = encode (-n)

-- Brute-force расшифровка
bruteForce :: String -> [String]
bruteForce text = map (\n -> decode n text) [1..25]
```

## Проект 5: Простая база данных

Хранение записей в памяти:

```haskell
module Database where

import qualified Data.Map as Map

data Record = Record
  { recId   :: Int
  , recName :: String
  , recAge  :: Int
  } deriving (Show)

type Database = Map.Map Int Record

-- CRUD
create :: Int -> String -> Int -> Database -> Database
create id name age db = Map.insert id (Record id name age) db

readRecord :: Int -> Database -> Maybe Record
readRecord id db = Map.lookup id db

update :: Int -> String -> Int -> Database -> Database
update id name age db =
  case Map.lookup id db of
    Nothing -> db
    Just _  -> Map.adjust (\r -> r { recName = name, recAge = age }) id db

delete :: Int -> Database -> Database
delete id = Map.delete id

listAll :: Database -> [Record]
listAll = Map.elems
```

## Проект 6: Текстовый анализатор

Анализ текстовых файлов:

```haskell
module TextAnalyzer where

import Data.Char (toLower, isAlpha)
import Data.List (sortBy, group, sort)
import Data.Ord (comparing)

data Analysis = Analysis
  { analysisWords   :: Int
  , analysisChars   :: Int
  , analysisLines   :: Int
  , analysisTopWords :: [(String, Int)]
  } deriving (Show)

analyze :: String -> Analysis
analyze text = Analysis
  { analysisWords   = length cleanedWords
  , analysisChars   = length text
  , analysisLines   = length (lines text)
  , analysisTopWords = take 10 topWords
  }
  where
    cleanedWords = filter (not . null)
                 $ map (map toLower . filter isAlpha) (Prelude.words text)
    freq  = sortBy (comparing (negate . snd))
          $ map (\ws -> (head ws, length ws)) $ group $ sort cleanedWords
    topWords = filter ((> 2) . snd) freq
```

## Проект 7: Игра "Угадай число"

```haskell
module GuessGame where

import System.Random (randomRIO)
import Text.Read (readMaybe)

guessGame :: IO ()
guessGame = do
  secret <- randomRIO (1, 100) :: IO Int
  putStrLn "I've thought of a number between 1 and 100!"
  guessLoop secret 0

guessLoop :: Int -> Int -> IO ()
guessLoop secret attempts = do
  putStrLn $ "Attempt #" ++ show (attempts + 1) ++ ": What's your guess?"
  input <- getLine
  case readMaybe input of
    Nothing -> do
      putStrLn "Please enter a valid number."
      guessLoop secret attempts
    Just guess -> do
      if guess == secret
        then putStrLn $ "Correct! You won in " ++ show (attempts + 1) ++ " attempts!"
        else do
          putStrLn $ if guess < secret then "Too low!" else "Too high!"
          guessLoop secret (attempts + 1)
```

---

[← Назад к оглавлению](../../index.md) | [→ Монады →](../10_monads/index.md)
