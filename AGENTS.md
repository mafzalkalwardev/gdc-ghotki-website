# Agents

Website for **Govt Degree College Ghotki** (boys college, Ghotki, Sindh, Pakistan).
Use exactly that name. It is a separate institution from Government Girls Degree College Ghotki.

- Read `PROJECT_STATUS.md` and `MEMORY.md` before editing.
- Query graphify before a broad file search, once `.planning/graphs/graph.json` exists.
- Keep the theme in `DESIGN.md`. Change it only when the user asks.
- Prefer the free stack recorded in `MEMORY.md`.
- Docs: `PRD.md`, `docs/RUNBOOK.md`, `docs/ARCHITECTURE.md`, `SECURITY.md`.

## Read first
1. `docs/PLAN.md`: requirements and design
2. `docs/TASKS.md`: what is done and what is next
3. `docs/RESEARCH.md`: what is known about the college, and what is not
4. `PRD.md` and `DESIGN.md`

## Stack
Django, server-rendered templates, plain CSS in `static/css/site.css` (no required build step),
SQLite locally, PostgreSQL in production. One app: `college`. GSAP is optional enhancement only.

## Commands
    python manage.py runserver
    python manage.py test
    python manage.py check
    python manage.py makemigrations && python manage.py migrate
    python manage.py setup_roles

## Rules
- Do not invent facts about the college (history, principal, fees, phone, results).
  Leave fields empty until the college provides them. Staff enter content in `/admin/`.
- Do not copy the girls college site's text, logo or photos.
- Many students are under 18: no student phone numbers, CNIC numbers, or identifiable
  photos without consent. Publish results only in a form the college has approved.
- Pages must be readable without JavaScript and work on small phones.
- First-year admission is handled by SECCAP. Do not build online admission or payments
  unless the owner asks.
- Add or update tests with each behavior change and run them before finishing.
- Never commit `.env`, `db.sqlite3` or `media/`.

## Agent skills

### Issue tracker

Issues live in GitHub Issues for this repository. See `docs/agents/issue-tracker.md`.

### Triage labels

Canonical labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context. See `docs/agents/domain.md`.
