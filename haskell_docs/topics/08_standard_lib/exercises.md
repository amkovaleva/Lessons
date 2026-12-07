# Упражнения: Стандартная библиотека

## Упражнение 1: Data.List

1. `myIntercalate :: String -> [String] -> String` — аналог intercalate
2. `myGroup :: Eq a => [a] -> [[a]]` — аналог group
3. `myNub :: Eq a => [a] -> [a]` — аналог nub

## Упражнение 2: Data.Char

1. `isPalindrome :: String -> Bool` — палиндром (игнорируя регистр)
2. `caesarCipher :: Int -> String -> String` — шифр Цезаря
3. `countVowels :: String -> Int` — количество гласных

## Упражнение 3: Data.Maybe

1. `safeGet :: Int -> [a] -> Maybe a` — получить элемент по индексу
2. `average :: [Double] -> Maybe Double` — среднее (Nothing для пустого)
3. `parseAll :: [String] -> [Maybe Int]` — парсинг всех строк

## Упражнение 4: Data.Either

1. `parseAllEither :: [String] -> [Either String Int]` — парсинг с ошибками
2. `collectErrors :: [Either String a] -> [String]` — собрать все ошибки
3. `collectSuccesses :: [Either String a] -> [a]` — собрать все успехи

## Упражнение 5: Комбинирование

1. `wordLengths :: String -> [Int]` — длины слов
2. `commonLetters :: String -> String -> [Char]` — общие буквы
3. `transposeMatrix :: [[a]] -> [[a]]` — транспонирование

## Упражнение 6: Продвинутое

1. `anagrams :: [String] -> [[String]]` — группы анаграмм
2. `sudoku :: [String] -> Maybe [String]` — простой решатель
3. `markdownHeaders :: String -> [(Int, String)]` — парсинг заголовков

---

[← Назад к теории](index.md)
