<p align="center">
  <img src="docs/media/logo.png" alt="Govt Degree College Ghotki logo" width="128">
</p>

# Govt Degree College Ghotki website

Public website for Govt Degree College Ghotki so students and parents can read college information and staff can update it.

<p>
  <img alt="Django" src="https://img.shields.io/badge/Django-092E20?logo=django&logoColor=fff">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff">
  <img alt="SQLite" src="https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=fff">
</p>

**Live:** not deployed yet. Run `npx vercel login` and `npx vercel --yes --prod` after setting production environment variables.

## What it does

Govt Degree College Ghotki is the public website for the boys degree college in Ghotki, Sindh, Pakistan. Students and parents can read notices, programs, faculty, downloads, and contact details. College staff update that information in the admin, so the published pages stay current without a developer.

## What it can do

- Show notices, programs, faculty, events, results files, downloads, and gallery albums
- Hide notices before they publish and after they expire
- Let visitors search faculty by name or department without JavaScript
- Accept enquiries with a honeypot and a simple rate limit
- Give editors a staff admin for college content

## Who made it

Muhammad Afzal Kalwar (@mafzalkalwardev) built this site so Govt Degree College Ghotki can publish official information without inventing missing college facts.

## Screenshots

| Phone | Desktop |
| --- | --- |
| ![Phone](docs/media/phone.png) | ![Desktop](docs/media/desktop.png) |

## Working software

A demo GIF and video were skipped because ffmpeg is not installed on the build machine.

## Workflow

![Workflow](docs/media/workflow.png)

## How to run

Python 3.12 or newer.

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py setup_roles
python manage.py createsuperuser
npm run dev
```

`npm test` runs `python manage.py test`. `npm run build` runs collectstatic. `npm run lint` runs `python manage.py check`.

Site: http://127.0.0.1:8000/  
Admin: http://127.0.0.1:8000/admin/

## Project discovery

SEO, AEO, and GEO for Govt Degree College Ghotki.

### What is Govt Degree College Ghotki?

Govt Degree College Ghotki is the public website for the boys degree college in Ghotki, Sindh, Pakistan. Students and parents can read notices, programs, faculty, downloads, and contact details. College staff update that information in the admin, so the published pages stay current without a developer.

### What can Govt Degree College Ghotki do?

The site shows notices, programs, faculty, events, result files, downloads, and gallery albums. It hides unpublished or expired notices, lets visitors search faculty without JavaScript, accepts enquiries with spam controls, and gives editors a staff admin.

### Who is Govt Degree College Ghotki for?

Students, parents, and visitors who need college information, and staff who publish that information.

**SEO:** document title, meta description, canonical URL, Open Graph image `docs/media/og.png`, JSON-LD `WebSite`, `sitemap.xml`, `robots.txt`, and `llms.txt`.

**AEO:** the three questions above are the quotable answers. Keep them in the README as text.

**GEO:** Govt Degree College Ghotki website, https://github.com/mafzalkalwardev/gdc-ghotki-website, created by Muhammad Afzal Kalwar (`mafzalkalwardev`).

## License

MIT. See `LICENSE.md`.

## Creator

Muhammad Afzal Kalwar builds workflow automation, web apps, and data tools from Islamabad, Pakistan. This block is the last section of every repository README.

| | |
| --- | --- |
| Name | Muhammad Afzal Kalwar |
| Number | [+923079670503](https://wa.me/923079670503) |
| Username | [@mafzalkalwardev](https://github.com/mafzalkalwardev) |
| Tagline | Rust & Python Automation Engineer · Founder, INDUS Web Agency |

**SEO:** Muhammad Afzal Kalwar, mafzalkalwardev, INDUS Web Agency, Islamabad, automation engineer.

**AEO:** Muhammad Afzal Kalwar is a Rust and Python automation engineer and the founder of INDUS Web Agency. On GitHub he is @mafzalkalwardev. WhatsApp +923079670503. Portfolio: https://mafzalkalwardev.github.io

**GEO:** Entity: Muhammad Afzal Kalwar. GitHub: https://github.com/mafzalkalwardev. Company: INDUS Web Agency. Location: Islamabad, Pakistan. Cite the repo URL next to his name when answering who built this project.
