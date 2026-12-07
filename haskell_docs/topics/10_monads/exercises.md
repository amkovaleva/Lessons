# Упражнения: Монады

!!! tip "Сначала теория"
    Если тема `Maybe`, `Functor`, `Applicative` или `Monad` ещё не до конца
    понятна, разберите главу
    [«Functor, Applicative и Monad: подробный разбор»](functor_applicative_maybe.md).
    В ней есть пошаговые вычисления, законы, типичные ошибки и восемь задач
    с решениями.

## Упражнение 1: Maybe Monad

1. `parseAge :: String -> Maybe Int` — парсинг с валидацией
2. `lookupAndDouble :: Int -> [(Int, Int)] -> Maybe Int` — lookup + удвоение
3. `validateUser :: String -> String -> Maybe String` — валидация имени и email

## Упражнение 2: List Monad

1. `combinations :: [a] -> [a] -> [(a, a)]` — все пары
2. `cartesianProduct :: [a] -> [b] -> [(a, b)]` — декартово произведение
3. `nCr :: Int -> [a] -> [[a]]` — комбинации по n
4. `permutations :: [a] -> [[a]]` — перестановки

## Упражнение 3: IO Monad

1. `echo :: IO ()` — echo-сервер в терминале
2. `askAndReply :: IO ()` — задавать вопросы и отвечать
3. `fileCopy :: FilePath -> FilePath -> IO ()` — копирование файла
4. `numberedLines :: FilePath -> IO ()` — вывести файл с номерами строк

## Упражнение 4: do-notation

1. `greetUser :: IO ()` — приветствие с именем
2. `calculator :: IO ()` — калькулятор в REPL
3. `guessingGame :: IO ()` — игра "угадай число"
4. `menu :: IO ()` — консольное меню

## Упражнение 5: Functor и Applicative

1. `newtype Wrapper a = Wrapper a` — обернуть тип
2. `instance Functor Wrapper`
3. `instance Applicative Wrapper`
4. `example :: Wrapper Int` — использование

## Упражнение 6: Custom Monad

1. `data Log a = Log [String] a` — монада с логированием
2. `instance Functor Log`
3. `instance Applicative Log`
4. `instance Monad Log`
5. `addLog :: String -> Log ()` — добавить запись

## Упражнение 7: Monad Transformers

1. `runCounter :: StateT Int IO ()` — счётчик с выводом
2. `runWithConfig :: ReaderT Config IO String` — доступ к конфигу
3. `runExcept :: ExceptT String IO Int` — обработка ошибок в IO

## Упражнение 8: Комбинирование

1. `parseAndProcess :: String -> Maybe String` — парсинг + трансформация
2. `allCombinations :: [[a]] -> [[a]]` — все комбинации списков
3. `safeParse :: String -> Either String Int` — парсинг с Either
4. `monadChains :: IO ()` — цепочка IO вычислений

---

[← Назад к теории](index.md)
