# Education Institute Management System

A Django web application for running an educational institute, with separate portals for **admins**, **teachers** and **students**, plus a public landing page.

## Features

- **Landing page** – institute info, programs and a contact form (singleton institute settings).
- **Admin panel** – manage students, teachers, courses and programs; read contact messages; add students to courses; view the blacklist.
- **Teacher portal** – registration and login, profile, courses, attendance view, create/delete tasks, review and **grade file submissions**, add a student to the blacklist.
- **Student portal** – registration and login, profile, enrolled courses, submit attendance, submit task files and see their grades, change password.

## Tech stack

Python · Django · SQLite · Bootstrap

## Project structure

```
EI/            # project settings and root URLs
education/     # admin, teacher and student features
landingPage/   # public landing page, programs, contact messages
```

## Getting started

```bash
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/.

> For anything beyond local development, set the `DJANGO_SECRET_KEY` environment variable and `DJANGO_DEBUG=False`.

Create the institute record from the Django admin (`/admin/`) so the landing page has content.
