# Student Record Management

A Django application for managing student records with SQLite and a responsive Bootstrap interface.

## Features

- Add, view, edit, and delete student records
- Search students by name or roll number
- Validate unique roll numbers and marks between 0 and 100

## Run locally on Windows

From the project folder, run:

```powershell
py -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py runserver
```

Open <http://127.0.0.1:8000/>.

The local SQLite database is not included in the repository. Running migrations creates a fresh `db.sqlite3`.

## Security

The default settings are for local development. Set `DJANGO_SECRET_KEY` to a secure value and configure `DEBUG` and `ALLOWED_HOSTS` before deployment.
