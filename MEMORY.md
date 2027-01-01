# Memory

## Decisions
- 2027-01-01 — Keep the project at `D:\gdc-ghotki-website` — the user named that folder at intake.
- 2027-01-01 — Keep Django and the existing starter — PLAN.md and AGENTS.md already name this stack, staff need `/admin/`, and pages must work without JavaScript. The Next.js default cannot meet those written requirements.
- 2027-01-01 — Leave unknown college facts empty — RESEARCH.md found no reliable principal, fees, phone, or history to publish.
- 2027-01-01 — Working colors stay deep green and gold until the college confirms its own — PLAN.md already uses those tokens and asks for confirmation.
- 2027-01-01 — Skip live deploy until Vercel login works — Django needs a server host, and `npx vercel whoami` failed.
- 2027-01-01 — Skip graphify snapshot — `graphify` is not on PATH and the GSD binary failed to start.

## Stack
- Django 6, server-rendered templates, SQLite locally — matches the starter, the admin workflow, and no-JS reading.
- Plain CSS plus optional GSAP from a CDN or static file — DESIGN.md motion without a required frontend build.
- pytest is not required; `python manage.py test` is the test command.

## Paid later
- Custom `.edu.pk` domain — launch skill forbids buying a domain; DEPLOY.md asks the college to register it.
- VPS or paid host with PostgreSQL — production notes exist, but this launch uses only a free host already available.
- Hosted Postgres — local SQLite is enough until the college provides a server.
- Vercel hobby deploy — `npx vercel whoami` failed with an invalid token, so login is required before a free deploy.
