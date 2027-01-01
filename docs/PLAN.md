# Website plan (as of 1 January 2027)

## Goal
Give students and parents correct information and let college staff update it without a
developer. Name: Govt Degree College Ghotki. Separate from the girls college.

## Reference: Government Girls Degree College Ghotki (https://ggdcghotki.edu.pk/)
Only search excerpts of its home page were readable; inner pages, visual design and
technology were not seen. Menu: About Us (principal's message, vision and mission,
affiliation and governance), Academics (programs, fee structure, timetable, curriculum),
Faculty, News and Events (announcements, news, events), Gallery, Downloads (admission and
challan forms), Contact (address, timings). The home page also showed a BS Botany 2027
admission banner and programs (Pre-Medical, Pre-Engineering, ICS, associate degree, BS).
Those programs are the girls college's, not ours.

## Pages
Home, About, Academics, Faculty, Notices, Events, Results, Downloads, Gallery, Contact.

## Quality targets
- Works on small phones and slow mobile data
- Readable without JavaScript, good contrast, keyboard navigation
- English first; Sindhi and Urdu later
- Found by searching the college name

## Not in version 1
Online admission (SECCAP handles first year: https://seccap.dgcs.gos.pk/), online fee
payment, student logins.

## Architecture
Visitors -> Nginx (HTTPS) -> Gunicorn -> Django (public pages and admin)
Django -> PostgreSQL (content) and file storage (PDFs, photos). Daily backup kept off the server.

## Design
Deep green with a warm gold accent on white (confirm the college's own colors). System
sans-serif, large text, clear headings. Home: header, admission banner, latest notices,
principal's message, programs, gallery, footer with contacts. Use real college photos.

Change from the first plan: the starter uses hand-written CSS instead of Tailwind, and no
HTMX, so there is no frontend build step.

## Security and privacy
HTTPS, strong passwords, two-step login for staff (still to build), administrator and
editor roles, PDF and image uploads only, spam protection on the enquiry form. Publish no
student phone numbers, CNIC numbers or identifiable photos without consent.

## Phases
1. Approval and content
2. Design sign-off (home, notices, faculty)
3. Core build (starter covers much of this)
4. Real content and testing on low-end phones
5. Launch: domain, HTTPS, backups, search engines
6. Staff training and a short written guide
