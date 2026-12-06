# StudyTrack — Student Task & Study Planner

A full-stack web application built with **Python**, **Django**, and **Django REST Framework** that helps students organize study tasks, set priorities and due dates, and track completion status.

## Features
- **User Authentication:** Secure login/logout with per-user task isolation (`ForeignKey` to Django's built-in `User` model).
- **Task Management (CRUD):** Create, view, filter (All / Pending / Completed), toggle completion, and delete tasks.
- **Django Admin Integration:** Custom `ModelAdmin` configuration with search and filtering.
- **REST API Endpoint:** Authenticated JSON endpoint (`/api/tasks/`) built with Django REST Framework (`ModelSerializer` and `ListCreateAPIView`).

## Tech Stack
- **Backend:** Python, Django, Django REST Framework
- **Frontend:** HTML, Tailwind CSS (CDN), Django Templates
- **Database:** SQLite

## Setup & Run Locally
```bash
git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
cd <your-repo-name>
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py createsuperuser
python3 manage.py runserver