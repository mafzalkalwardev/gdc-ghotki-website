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

Not live yet. This is a Django server app, so GitHub Pages cannot host it. Vercel was skipped because `npx vercel whoami` reported an invalid token.

Exact unpaid next step:

```
npx vercel login
npx vercel --yes --prod
```

Set `DEBUG=false`, a long `SECRET_KEY`, `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS` in the host environment before that deploy. Production notes for a college server are in `docs/DEPLOY.md`. A custom domain and a VPS stay paid-later.

## Environment

See `.env.example`.
