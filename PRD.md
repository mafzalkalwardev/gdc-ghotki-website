# PRD — Govt Degree College Ghotki website

## Problem

Students and parents of Govt Degree College Ghotki (boys college, Ghotki, Sindh, Pakistan) do not have a reliable public site for notices, programs, faculty, downloads, and contact details, and college staff cannot update that information without a developer.

## Users

- Students and parents looking for notices, programs, results files, forms, and contact details, often on a small phone and slow mobile data.
- College staff who publish notices, faculty, programs, events, gallery photos, and downloads through the Django admin.
- Site administrators who manage staff accounts and the college profile.

## Stories

- As a student, I want to read current notices and news, so that I do not miss admission, exam, or campus announcements.
- As a parent, I want to see programs, downloads, and contact details, so that I can plan visits and paperwork without calling for every form.
- As a visitor, I want faculty listed by department with search and filter, so that I can find a teacher without scrolling the whole list.
- As a visitor, I want to send an enquiry, so that the college can reply without publishing student phone numbers on the site.
- As an editor, I want to publish, schedule, and expire notices and upload PDFs or photos, so that the public site stays current.
- As an administrator, I want editor and admin roles, so that content staff cannot manage user accounts.
- As a searcher, I want the college name, pages, and structured data to be findable, so that people reach this college and not a similarly named institution.

## Non-goals

- Online first-year admission. SECCAP handles that.
- Online fee payment.
- Student logins or a student portal.
- Inventing history, principal name, fees, phone numbers, results, or photos.
- Copying text, logo, or photos from Government Girls Degree College Ghotki.
- Publishing student phone numbers, CNIC numbers, or identifiable student photos without consent.
- Sindhi and Urdu translation in version 1.
- A custom domain, paid hosting, or a VPS in this launch.

## Success

- Every public page loads with empty content and with staff-entered content.
- Scheduled and expired notices stay hidden.
- The enquiry form saves a real message, ignores the honeypot, and rate-limits repeats.
- Staff can update content in `/admin/` without a code change.
- Pages work on a 320px-wide phone, remain readable without JavaScript, and can be found by the college name.

## Constraints

Free tools only unless a paid tool is listed under Paid later.

- Django, server-rendered templates, and the existing `college` app.
- SQLite locally; PostgreSQL only when production environment variables are set.
- No frontend build step required for reading the site.
- Do not invent college facts. Leave unknown fields empty for staff to fill.
- Many students are under 18: privacy rules in `AGENTS.md` apply.
- English first.

## Acceptance criteria

- [x] Home, About, Academics, Faculty, Notices, Events, Results, Downloads, Gallery, and Contact return 200 when the database is empty.
- [x] Live notices appear; future and expired notices do not; a hidden notice detail returns 404.
- [x] Faculty can be filtered by department and searched by name without JavaScript.
- [x] Enquiry POST saves one row, rejects the honeypot, and stops after the hourly limit.
- [x] Uploads accept only PDF and image types within the size limit.
- [x] Editors can change college content and cannot manage users.
- [x] Custom 404 and 500 pages render.
- [ ] Title, description, canonical, Open Graph, JSON-LD, `sitemap.xml`, `robots.txt`, and `llms.txt` are present.
- [x] Layouts hold at 320, 768, 1024, and 1440 with no horizontal scroll.
- [x] `python manage.py test` passes.
- [x] No secrets, `.env`, `db.sqlite3`, or `media/` files are committed.
