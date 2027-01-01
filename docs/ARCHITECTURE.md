# Architecture

## Runtime

Django 6 serves public pages and the staff admin. Gunicorn is the production app server. Nginx is the planned reverse proxy. Local work uses `python manage.py runserver`.

## Request path

1. A visitor requests a public URL such as `/notices/`.
2. `config.urls` sends the path to `college.urls`.
3. A view in `college.views` reads SQLite or PostgreSQL through `college.models`.
4. A template in `templates/college/` renders HTML. `college.context.college_profile` adds the singleton `CollegeProfile`.
5. Static CSS and optional GSAP load from `static/`. Uploaded files live under `media/` in development.

Staff sign in at `/admin/`. Editors belong to the Editor group created by `python manage.py setup_roles`.

## Data store

- `CollegeProfile` — one row of site-wide text and contact fields.
- `Department`, `Faculty`, `Program` — academics.
- `Notice` — scheduled public notices.
- `Event`, `Download`, `Album`, `Photo` — events, files, gallery.
- `Enquiry` — contact form messages.

Local default: SQLite at `db.sqlite3`. Production: PostgreSQL when `DB_NAME` is set.

## Tests

`college/tests.py` holds Django `TestCase` coverage. Run `python manage.py test`.
