# Run

## Requirements

- Python 3.12 or newer
- pip

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py setup_roles
python manage.py createsuperuser
```

On macOS or Linux, use `source .venv/bin/activate` and `cp .env.example .env`.

## Develop

```
python manage.py runserver
```

Site: http://127.0.0.1:8000/  
Admin: http://127.0.0.1:8000/admin/

## Test

```
python manage.py test
python manage.py check
```

## Build

```
python manage.py collectstatic --noinput
```

There is no JavaScript bundle. CSS lives in `static/css/site.css`.

## Deploy

Not live yet. Production notes are in `docs/DEPLOY.md`. A custom domain and a VPS are paid-later items. If a free host cannot run Django, the exact unpaid next step will be written here after the ship phase.

## Environment

See `.env.example`.
