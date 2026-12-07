# Работа с файлами в Haskell

## Модуль System.IO

Основной модуль для работы с файлами — `System.IO`:

```haskell
module Main where

import System.IO

main :: IO ()
main = do
  -- Открытие файла
  handle <- openFile "test.txt" ReadMode
  content <- hGetContents handle

  -- Вывод содержимого
  putStrLn content

  -- Закрытие
  hClose handle
```

## Основные операции

### Чтение файлов

```haskell
-- Простое чтение всего файла
readFile :: FilePath -> IO String

-- Чтение с явным handle
hGetContents :: Handle -> IO String

-- Чтение построчно
hGetLine :: Handle -> IO String

-- Готовой hGetLines в System.IO нет: читаем всё содержимое
-- и разбиваем его на строки
readAllLines :: Handle -> IO [String]
readAllLines handle = lines <$> hGetContents handle

-- Пример
readAll :: IO ()
readAll = do
  content <- readFile "data.txt"
  putStrLn content
```

### Запись файлов

```haskell
-- Перезапись (создаёт новый файл)
writeFile :: FilePath -> String -> IO ()

-- Добавление в конец
appendFile :: FilePath -> String -> IO ()

-- Запись через handle
hPutStr :: Handle -> String -> IO ()
hPutStrLn :: Handle -> String -> IO ()

-- Пример
writeExample :: IO ()
writeExample = do
  writeFile "output.txt" "Hello, File!"
  appendFile "output.txt" "\nAdded line"
```

### Модификация файлов

```haskell
-- Прочитать, изменить, записать
modifyFile :: FilePath -> (String -> String) -> IO ()
modifyFile path transform = do
  content <- readFile path
  let newContent = transform content
  -- readFile ленивый: без этой строки файл может быть усечён
  -- до того, как содержимое будет прочитано
  length newContent `seq` writeFile path newContent

-- Пример: перевести в верхний регистр
toUpperCase :: FilePath -> IO ()
toUpperCase path = modifyFile path map toUpper
```

## Тип FilePath

```haskell
-- FilePath = String
-- Абсолютные пути (Windows)
absolutePath :: FilePath
absolutePath = "C:\\Users\\Anastasia\\Lessons\\file.txt"

-- Относительные пути
relativePath :: FilePath
relativePath = "docs/file.txt"

-- Конкатенация путей (импорт должен стоять в начале модуля)
import System.FilePath

fullPath :: FilePath
fullPath = "docs" </> "file.txt"  -- "docs/file.txt"
```

## Обработка ошибок при работе с файлами

```haskell
import System.IO
import Control.Exception
import Data.Either (isRight)

-- Безопасное чтение
safeRead :: FilePath -> IO (Maybe String)
safeRead path = do
  result <- try readStrict :: IO (Either IOException String)
  case result of
    Left  _       -> return Nothing
    Right content -> return (Just content)
  where
    -- readFile ленивый, поэтому дочитываем файл внутри try
    readStrict = do
      content <- readFile path
      length content `seq` return content

-- Безопасная запись
safeWrite :: FilePath -> String -> IO Bool
safeWrite path content = do
  result <- try (writeFile path content) :: IO (Either IOException ())
  return (isRight result)
```

## Пример: парсинг CSV

```haskell
import Data.List (dropWhileEnd, intercalate)
import Data.List.Split (splitOn)  -- пакет split

-- Парсинг одной строки CSV
parseCSVLine :: String -> [String]
parseCSVLine line =
  let parts = splitOn "," line
  in map trim parts
  where
    trim = dropWhileEnd (`elem` " \t")
         . dropWhile (`elem` " \t")

-- Парсинг всего файла
parseCSV :: FilePath -> IO [[String]]
parseCSV path = do
  content <- readFile path
  return $ map parseCSVLine (lines content)

-- Запись CSV
writeCSV :: FilePath -> [[String]] -> IO ()
writeCSV path rows =
  writeFile path $ intercalate "\n" (map (intercalate ",") rows)
```

## Пример: логирование

```haskell
import Data.Time

-- Логирование с временной меткой
logMessage :: FilePath -> String -> IO ()
logMessage path message = do
  now <- getCurrentTime
  let timestamp = show now
  appendFile path $ timestamp ++ " | " ++ message ++ "\n"
```

## Что дальше?

Перейдите к разделу [Типы и классы типов](../06_oop/) для изучения пользовательских типов данных.

---

[← Назад к оглавлению](../../index.md) | [→ Типы и классы типов →](../06_oop/index.md)
