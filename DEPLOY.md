# Live deploy script: GitHub → Neon → Vercel

Run through this in front of the class. Each step is small on purpose so
students can see what each tool is actually doing.

## Step 1 — Push the code to GitHub

```bash
git init
git add .
git commit -m "BikeZone: Python/Django teaching app"
```

Create a new **empty** repository on GitHub (no README/.gitignore —
you already have them), then:

```bash
git remote add origin https://github.com/<your-username>/bikezone.git
git branch -M main
git push -u origin main
```

Talking point: this is just a plain Django project — nothing GitHub- or
Vercel-specific about the code itself yet.

## Step 2 — Create the Neon Postgres database

1. Go to **console.neon.tech** and sign in (GitHub login works).
2. **New Project** → name it `bikezone` → pick a region near you → create.
3. On the project dashboard, copy the **connection string** shown
   (it looks like):
   ```
   postgresql://neondb_owner:xxxxxxxx@ep-xxxx-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require
   ```
   Use the **pooled** connection string (the one with `-pooler` in the
   hostname) — it's the one meant for serverless apps like this.

Talking point: this one string is the *only* thing that changes between
"my laptop" and "the real internet" — that's the whole point of reading
`DATABASE_URL` from an environment variable in `settings.py`.

## Step 3 — Point the app at Neon and run migrations once

Locally, temporarily set the Neon URL and run migrations against it
(this creates the tables in Neon, same as `migrate` did for SQLite):

```bash
# PowerShell
$env:DATABASE_URL = "postgresql://...your Neon pooled URL..."
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data
```

```bash
# bash
export DATABASE_URL="postgresql://...your Neon pooled URL..."
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data
```

## Step 4 — Generate static files and commit them

```bash
python manage.py collectstatic --noinput
git add staticfiles
git commit -m "Add collected static files for deployment"
git push
```

## Step 5 — Deploy to Vercel

1. Go to **vercel.com** → **Add New Project** → import your GitHub repo.
2. Framework preset: **Other** (Vercel will use the included
   `vercel.json`, which points at `bikezone/wsgi.py`).
3. Add **Environment Variables** (Project Settings → Environment Variables):

   | Key | Value |
   |---|---|
   | `SECRET_KEY` | a long random string (generate one below) |
   | `DEBUG` | `False` |
   | `DATABASE_URL` | your Neon pooled connection string from Step 2 |
   | `ALLOWED_HOSTS` | `your-project-name.vercel.app` |

   Generate a secret key:
   ```bash
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```
4. Click **Deploy**. Open the generated `*.vercel.app` URL.

## Every time you change code after this

```bash
python manage.py collectstatic --noinput   # if templates/static changed
git add .
git commit -m "..."
git push
```

Vercel redeploys automatically on every push to `main`. If you changed
models, also re-run `migrate` against `DATABASE_URL` pointed at Neon (Step 3)
before pushing — Vercel never runs `migrate` for you.

## If Vercel's Python builder gives you trouble mid-class

Vercel's `@vercel/python` runtime is aimed at serverless functions, not
long-running WSGI apps, so availability/behaviour can shift. If it's not
cooperating live, Render or Railway are both Django-friendly fallbacks
that run `gunicorn bikezone.wsgi` directly — worth keeping as a backup
in your back pocket, same Neon `DATABASE_URL` works unchanged there.
