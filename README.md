# MP Visit

Django project (mpvisit.in).

## Local run
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
set DJANGO_SETTINGS_MODULE=config.settings.dev
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Secrets live in `.env` (see `.env.example`), never committed.
`config.settings.dev` uses SQLite; production uses MySQL via `.env`.

## Pipeline
GitHub Actions (`.github/workflows/ci.yml`) runs check, migration check, migrate and tests on every push/PR.
