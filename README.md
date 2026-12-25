# Movie Catalog API

REST/JSON:API сервис на FastAPI для управления каталогом фильмов: фильмы, возрастные рейтинги и жанры. Реализованы связи «фильм → рейтинг» (many-to-one) и «фильм ↔ жанр» (many-to-many через ассоциативную таблицу). API построен по спецификации **JSON:API 1.0** с помощью `fastapi-jsonapi`.

---

## Возможности

- CRUD для **фильмов** (`/api/movies`), **возрастных рейтингов** (`/api/age-ratings`), **жанров** (`/api/genres`).
- JSON:API-формат запросов/ответов (`data`, `type`, `id`, `attributes`, `relationships`, `included`, `meta`).
- Связи:
  - `Movie.age_rating_obj` → `AgeRating` (many-to-one, FK `age_rating_id`).
  - `Movie.genres` ↔ `Genre.movies` (many-to-many через `movie_genre_association`).
- Поддержка `include` (например, `?include=age_rating_obj,genres`) и пагинации (`page[size]`, `page[number]`).
- Асинхронный доступ к PostgreSQL через SQLAlchemy 2.0 (`AsyncSession`, `asyncpg`/`psycopg`).
- Миграции схемы и данных через Alembic.
- Валидация входных/выходных данных через Pydantic.
- Конфигурация через `.env` (`pydantic-settings`).

---

## Стек

- Python 3.12+
- FastAPI, `fastapi-jsonapi`
- SQLAlchemy 2.0 (async), Alembic
- PostgreSQL (драйвер `asyncpg` или `psycopg` 3)
- Pydantic v2, `pydantic-settings`
- Uvicorn
- (опционально) Docker / Docker Compose

---

## Структура проекта

```text
movie-catalog/
├── alembic/                  # Миграции базы данных (Alembic)
│   ├── versions/             # Файлы миграций
│   ├── env.py                # Конфигурация окружения Alembic
│   └── script.py.mako        # Шаблон для новых миграций
├── api/                      # Слой API (эндпоинты и роутеры)
│   ├── __init__.py
│   ├── build_jsonapi_app.py  # Сборка приложения/роутеров по стандарту JSON:API
│   └── generic_view.py       # Базовые (generic) представления
├── core/                     # Ядро приложения и настройки
│   ├── __init__.py
│   └── config.py             # Конфигурация приложения (Pydantic Settings)
├── models/                   # Модели БД (SQLAlchemy)
│   ├── mixins/               # Миксины для моделей
│   │   ├── __init__.py
│   │   └── int_id_pk.py      # Миксин целочисленного первичного ключа
│   ├── __init__.py
│   ├── age_rating.py         # Модель возрастного рейтинга
│   ├── base.py               # Базовый класс модели
│   ├── db_helper.py          # Подключение к БД и сессии
│   ├── genre.py              # Модель жанра
│   ├── movie.py              # Модель фильма
│   └── movie_genre.py        # Связующая таблица фильм-жанр
├── schemas/                  # Схемы валидации и сериализации (Pydantic)
│   ├── __init__.py
│   ├── age_rating.py         # Схемы для возрастного рейтинга
│   ├── genre.py              # Схемы для жанра
│   └── movie.py              # Схемы для фильма
├── utils/                    # Вспомогательные утилиты
│   ├── __init__.py
│   └── case_converter.py     # Конвертация регистра (camelCase <-> snake_case)
├── .env                      # Локальные переменные окружения (не коммитится)
├── .env.template             # Шаблон переменных окружения
├── .gitignore                # Игнорируемые файлы Git
├── alembic.ini               # Конфигурационный файл Alembic
├── app_lifespan.py           # Управление жизненным циклом приложения (lifespan)
├── create_app.py             # Фабрика создания приложения
├── main.py                   # Точка входа для запуска сервера
└── requirements.txt          # Зависимости проекта
```

## Установка 
```text
git clone <repo-url>
cd movie-catalog

python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

Шаблон для .env в файле .env.template 

Применение миграций - alembic upgrade head
