# Упражнения: Мини-проекты

## Проект 1: To-Do List — расширение

1. `deleteTask :: Int -> TodoList -> TodoList` — удалить задачу по индексу
2. `editTask :: Int -> String -> TodoList -> Maybe TodoList` — редактировать
3. `searchTasks :: String -> TodoList -> [Task]` — поиск по имени
4. `saveToFile :: FilePath -> TodoList -> IO ()` — сохранение в файл
5. `loadFromFile :: FilePath -> IO TodoList` — загрузка из файла

## Проект 2: Калькулятор — расширение

1. `parseExpr :: String -> Maybe Expr` — парсер с приоритетами
2. `eval :: Expr -> Maybe Double` — вычисление
3. `main :: IO ()` — REPL калькулятор
4. `supportsParens :: String -> Bool` — поддержка скобок

## Проект 3: Анализатор логов — расширение

1. `parseLogFile :: FilePath -> IO [LogEntry]` — парсинг файла
2. `filterByDate :: String -> [LogEntry] -> [LogEntry]` — фильтрация по дате
3. `generateReport :: [LogEntry] -> String` — отчёт
4. `exportCSV :: FilePath -> [LogEntry] -> IO ()` — экспорт в CSV

## Проект 4: Шифр — расширение

1. `vigenereCipher :: String -> String -> String` — шифр Виженера
2. `frequencyAnalysis :: String -> [(Char, Double)]` — частотный анализ
3. `breakVigenere :: String -> IO String` — взлом шифра Виженера

## Проект 5: База данных — расширение

1. `query :: (Record -> Bool) -> Database -> [Record]` — запрос с предикатом
2. `findById :: Int -> Database -> IO (Maybe Record)` — поиск в IO
3. `exportJSON :: FilePath -> Database -> IO ()` — экспорт в JSON

## Проект 6: Текстовый анализ — расширение

1. `analyzeFile :: FilePath -> IO Analysis` — анализ файла
2. `compareTexts :: String -> String -> Analysis` — сравнение двух текстов
3. `wordCloud :: String -> [(String, Int)]` — облако слов (топ-50)

## Проект 7: Игра — расширение

1. `hardMode :: IO ()` — режим с подсказками
2. `multipleGames :: IO ()` — серия игр
3. `saveHighScore :: FilePath -> Int -> IO ()` — рекорды

## Проект 8: Финальный проект

Создайте полноценное приложение на выбор:

- **Контактная книга** — CRUD с сохранением в файл
- **Бюджетный трекер** — учёт доходов/расходов
- **QR-генератор** — генерация простых паттернов
- **HTTP-сервер** — простой веб-сервер (с warp/wai)
- **TUI-приложение** — текстовый UI (с brick/vty или haskeline)

---

[← Назад к оглавлению](../../index.md)
