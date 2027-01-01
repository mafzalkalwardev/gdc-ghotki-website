# Deployment notes (Linux server). Not yet tested on a real server.

1. Install Python, PostgreSQL and Nginx. Create a database and user.
2. Copy the project, create a virtualenv, then `pip install -r requirements.txt`.
3. Create `.env` from `.env.example`: DEBUG=false, a long random SECRET_KEY, your
   ALLOWED_HOSTS and CSRF_TRUSTED_ORIGINS, and the DB_ values.
4. Run `python manage.py migrate`, `collectstatic`, `setup_roles`, `createsuperuser`,
   and `check --deploy`.
5. Run `gunicorn config.wsgi` as a systemd service bound to 127.0.0.1:8000.
6. In Nginx: serve `/static/` from `staticfiles/` and `/media/` from `media/`; proxy the
   rest with the Host, X-Real-IP and X-Forwarded-Proto headers set; set
   `client_max_body_size 20m;` and add `limit_req` for `/contact/` and `/admin/login/`.
7. Add HTTPS (for example with Certbot).
8. Back up the database and `media/` daily to another machine, and test a restore.

Domain: ask for an .edu.pk name (for example gdcghotki.edu.pk, availability unchecked).
Register domain and hosting in the college's name.
