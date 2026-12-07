# Упражнения: Обработка ошибок

## Упражнение 1: Maybe

1. `safeIndex :: Int -> [a] -> Maybe a` — безопасный индекс списка
2. `safeTail :: [a] -> Maybe [a]` — безопасный tail
3. `safeLast :: [a] -> Maybe a` — безопасный last
4. `fromMaybeDefault :: a -> [a] -> a` — head с дефолтом

## Упражнение 2: Maybe — вычисления

1. `parseInt :: String -> Maybe Int` — парсинг числа
2. `sqrtSafe :: Double -> Maybe Double` — корень (Nothing для отрицательных)
3. `calculate :: String -> Maybe Double` — цепочка: parse → sqrt → +1

## Упражнение 3: Either

1. `divide :: Double -> Double -> Either String Double` — деление с ошибкой
2. `parseAge :: String -> Either String Int` — парсинг возраста (0-150)
3. `validateEmail :: String -> Either String String` — валидация email

## Упражнение 4: Chain

1. `parseAndDouble :: String -> Maybe Int` — parse → double → guard positive
2. `step1, step2, step3 :: Int -> Either String Int` — цепочка с Either
3. `pipeline :: Int -> Either String Int` — compose steps

## Упражнение 5: Комбинирование

1. `lookupOrDefault :: Eq k => k -> v -> [(k, v)] -> v` — lookup с default
2. `safeMap :: (a -> Maybe b) -> [a] -> [Maybe b]` — map возвращающий Maybe
3. `sequenceMaybe :: [Maybe a] -> Maybe [a]` — собрать Maybe в Maybe [a]

## Упражнение 6: Комбинирование с Either

1. `sequenceEither :: [Either String a] -> Either String [a]`
2. `validateAll :: [Either String a] -> Either String [a]` — все валидны?
3. `firstError :: [Either String a] -> Either String a` — первая ошибка или первый успех

---

[← Назад к теории](index.md)
