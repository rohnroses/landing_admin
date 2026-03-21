# Landing Admin

FastAPI-проект для управления контентом лендинга и отдачи публичной страницы.

Сейчас в проекте есть:
- публичный лендинг на `/`
- `sqladmin`-админка на `/admin`
- агрегирующий API на `/api/landing`
- тестовые данные и ассеты под стиль MonteGroup

## Stack

- FastAPI
- SQLAlchemy 2.x
- PostgreSQL
- Alembic
- sqladmin
- Pydantic v2

## Quick Start

Создай локальный файл `.env`, используя шаблон из `.env.example`:

```env
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/landing_db
```

Подними проект:

```bash
cd /home/kaishi/Project/landing_admin
source venv/bin/activate
alembic upgrade head
python3 -m app.db.seed
uvicorn app.main:app --reload
```

После запуска:
- `http://127.0.0.1:8000/` — публичный лендинг
- `http://127.0.0.1:8000/admin` — админка
- `http://127.0.0.1:8000/api/landing` — JSON с контентом

## Project Structure

```text
app/
├── api/
│   ├── deps.py
│   └── landing.py
├── db/
│   ├── database.py
│   └── seed.py
├── models/
├── schemas/
├── static/
└── main.py
```

## Content Models

- `images` — изображения и asset-ссылки
- `sections` — текстовые блоки лендинга
- `stat_card` — статистика
- `case_card` — кейсы
- `case_feature` — метрики/фичи кейсов
- `partners3` — партнеры
- `social_network` — соцсети

## Useful Commands

Установить зависимости:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Применить миграции:

```bash
source venv/bin/activate
alembic upgrade head
```

Заполнить БД тестовыми данными:

```bash
source venv/bin/activate
python3 -m app.db.seed
```

Создать новую миграцию:

```bash
source venv/bin/activate
alembic revision --autogenerate -m "describe changes"
```

## Public Frontend

Публичный фронт лежит в:

- [index.html](/home/kaishi/Project/landing_admin/app/static/index.html)
- [styles.css](/home/kaishi/Project/landing_admin/app/static/styles.css)
- [app.js](/home/kaishi/Project/landing_admin/app/static/app.js)

FastAPI:
- монтирует `/static`
- отдает `index.html` на `/`
- отдает данные через `/api/landing`

## Key Files

- [app/main.py](/home/kaishi/Project/landing_admin/app/main.py)
- [app/api/landing.py](/home/kaishi/Project/landing_admin/app/api/landing.py)
- [app/db/seed.py](/home/kaishi/Project/landing_admin/app/db/seed.py)
- [app/db/database.py](/home/kaishi/Project/landing_admin/app/db/database.py)

## Notes

- сидер перезаписывает контентные таблицы
- Alembic использует sync URL через `alembic/env.py`
- без запущенного PostgreSQL миграции и сиды не сработают
