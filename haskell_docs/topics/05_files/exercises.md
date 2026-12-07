# Упражнения: Работа с файлами

## Упражнение 1: Чтение и запись

1. `copyFileContents :: FilePath -> FilePath -> IO ()` — скопировать содержимое
2. `countLines :: FilePath -> IO Int` — посчитать строки в файле
3. `wordCount :: FilePath -> IO Int` — посчитать слова в файле

## Упражнение 2: Трансформация файлов

1. `reverseLines :: FilePath -> IO ()` — перевернуть порядок строк
2. `uppercaseFile :: FilePath -> IO ()` — перевести всё в верхний регистр
3. `removeEmptyLines :: FilePath -> IO ()` — удалить пустые строки

## Упражнение 3: Парсинг данных

1. `readInts :: FilePath -> IO [Int]` — прочитать файл с числами
2. `average :: [Double] -> Double` — среднее значение
3. `stats :: FilePath -> IO (Double, Double, Double)` — min, max, average

## Упражнение 4: Логирование

1. `logToFile :: FilePath -> String -> IO ()` — добавить запись с timestamp
2. `readLogs :: FilePath -> IO [String]` — прочитать все логи
3. `filterLogs :: FilePath -> String -> IO [String]` — логи с определённым ключом

## Упражнение 5: CSV

1. `parseCSVLine :: String -> [String]` — парсинг одной строки
2. `writeCSV :: FilePath -> [[String]] -> IO ()` — запись CSV
3. `getColumn :: Int -> [[String]] -> [String]` — извлечь столбец

## Упражнение 6: Комбинирование

Создайте файл `file_challenges.hs`:

1. `mergeFiles :: FilePath -> FilePath -> FilePath -> IO ()` — объединить два файла
2. `diffLines :: FilePath -> FilePath -> IO [String]` — различия строк
3. `replaceInFile :: FilePath -> String -> String -> IO ()` — замена текста

---

[← Назад к теории](index.md)
