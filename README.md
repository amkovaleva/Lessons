# Lessons — учебные материалы по Python и Haskell

Единый сайт с теорией, примерами кода и упражнениями для студентов.
Собран на [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

## Структура проекта

```
Lessons/
├── mkdocs.yml              # единая конфигурация сайта
├── requirements.txt        # зависимости MkDocs
├── docs/
│   ├── index.md            # главная страница
│   ├── python/             # курс Python
│   │   ├── index.md
│   │   └── topics/         # 10 тем: теория, примеры, упражнения
│   └── haskell/            # курс Haskell
│       ├── index.md
│       ├── topics/         # 10 тем: теория и упражнения
│       └── assignments/    # самостоятельные работы, PDF и HTML
└── scripts/
    └── merge_site.py       # одноразовый скрипт объединения
```

## Первый запуск

Если в корне ещё остались папки `python_docs/` и `haskell_docs/`, перенесите их
в `docs/` одной командой:

```powershell
python scripts/merge_site.py
```

Скрипт переносит оба курса, самостоятельные работы, PDF/HTML-варианты и
удаляет устаревшие `.nav` и вложенный `haskell_docs/mkdocs.yml`.
Повторный запуск безопасен: при наличии `docs/python` или `docs/haskell`
он завершится с понятной ошибкой, ничего не удаляя.

## Быстрый старт

```powershell
# 1. Виртуальное окружение (если ещё не создано)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Зависимости
pip install -r requirements.txt

# 3. Локальный сервер с автообновлением
mkdocs serve
```

Сайт откроется по адресу <http://127.0.0.1:8000/>.

## Сборка и деплой

```powershell
# Проверить сборку
mkdocs build

# Собрать и опубликовать на GitHub Pages (ветка gh-pages)
mkdocs gh-deploy
```

В репозитории также есть workflow `.github/workflows/deploy.yml`:
он собирает сайт и публикует его через GitHub Actions → Pages при пуше в `main`.


## Как добавить новую тему

1. Создайте папку `docs/python/topics/11_new_topic/` (или в `docs/haskell/topics/`).
2. Добавьте `index.md` с теорией и `exercises.md` с упражнениями.
3. Если нужны примеры кода — создайте подпапку `examples/`.
4. Пропишите новую тему в `nav` файла `mkdocs.yml`.
5. Проверьте через `mkdocs serve`.

## Полезные ссылки

- [Документация MkDocs](https://www.mkdocs.org/)
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/)
- [Python](https://docs.python.org/3/)
- [Haskell](https://www.haskell.org/documentation/)
