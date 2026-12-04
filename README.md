# BikeZone — a Python + Django teaching app

A small bike shop website built to walk students through core Python and
Django concepts in one real codebase, then deploy it live with
**GitHub + Neon (Postgres) + Vercel**.

See [`TOPICS.md`](TOPICS.md) for a topic-by-topic map of exactly which file
covers which concept — use it as your lecture outline.

## What's inside

- `python_basics/` — 11 standalone scripts, one per core Python topic.
  Run each one directly (`python python_basics/01_variables_and_types.py`)
  before showing students the matching idea inside the Django app.
- `bikezone/` — the Django **project** (settings, root URLs, WSGI/ASGI).
- `shop/` — the Django **app**: models, views, forms, admin, templates,
  signals, middleware, custom template tags, a custom management command.

## 1. Local setup

```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt

copy .env.example .env      # Windows
# cp .env.example .env      # macOS/Linux
```

By default `.env` has no `DATABASE_URL`, so the app runs on **SQLite** —
nothing else to install locally.

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data      # loads demo categories + bikes
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the site and `/admin/` for the admin.

## 2. Suggested live-demo flow

1. Run the `python_basics/0N_*.py` scripts one at a time, explaining each
   concept in isolation (variables → OOP → decorators/generators).
2. Open the matching file in `shop/` for each topic (see `TOPICS.md`) and
   show the *same* idea doing real work: a `class` becomes a `Bike` model,
   a decorator becomes `@login_required`, etc.
3. Run the dev server, click through the site, open `/admin/`.
4. Switch to [`DEPLOY.md`](DEPLOY.md) and deploy live: GitHub → Neon →
   Vercel, then open the public URL on the projector.

## Everyday commands

| Command | Purpose |
|---|---|
| `python manage.py runserver` | start the dev server |
| `python manage.py makemigrations` | generate migration files from model changes |
| `python manage.py migrate` | apply migrations to the database |
| `python manage.py createsuperuser` | create an admin login |
| `python manage.py seed_data` | load demo categories & bikes |
| `python manage.py collectstatic` | gather static files into `staticfiles/` (needed before deploying) |
| `python manage.py shell` | interactive Python shell with Django loaded — great for live ORM demos |
