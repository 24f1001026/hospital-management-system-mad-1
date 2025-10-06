# Hospital Management System (MAD project)

Lightweight Flask-based hospital management system used for a diploma project.

This repository contains a small Flask app with SQLAlchemy models and simple HTML templates. It is intended for learning and local development.

## Quick facts
- Framework: Flask
- ORM: Flask-SQLAlchemy
- Database: SQLite (file-based)
- Entrypoint: `app.py` (runs on port 8000 by default)

## What this app does (big picture)
- `app.py` wires a Flask app, configures SQLAlchemy and creates database tables using `db.create_all()` inside an application context.
- `models.py` defines the data models: `Admin`, `Doctor`, `Patient`, `Appointment`, `treatment`, and `department`. Foreign keys reference table names (e.g. `patient.patient_id`, `doctor.doctor_id`).
- Templates live in the `templates/` folder and are rendered by the routes defined in `app.py` (`/`, `/login`, `/registration`).

## Important files
- `app.py` — application setup, config (SECRET_KEY, SQLALCHEMY_DATABASE_URI), and routes. Runs with `python app.py` and listens on port `8000` with debug on.
- `models.py` — SQLAlchemy models and `db = SQLAlchemy()` instance.
- `templates/` — contains `home.html`, `login.html`, `registration.html`.
- `instance/HMS.db` — a copy of the SQLite database (if present). Note: the app is configured with `SQLALCHEMY_DATABASE_URI = 'sqlite:///HMS.db'` which will create/use `HMS.db` in the current working directory (not `instance/`) unless you change the URI.

## Setup (Windows / PowerShell)
These steps assume a recent Python installation. The repository contains a compiled bytecode file (`models.cpython-313.pyc`) which indicates a CPython 3.13 interpreter was used to create it — the app itself is compatible with common Python 3.10+ interpreters.

1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install Flask Flask-SQLAlchemy
```

3. Run the app:

```powershell
python .\app.py
```

Open http://127.0.0.1:8000/ in your browser.

## Database notes and gotchas
- The app uses `db.create_all()` at startup to create tables automatically. There is no migration tool (Flask-Migrate) configured, so schema changes are destructive if you recreate the DB.
- Current config uses `sqlite:///HMS.db`. If you prefer the `instance/HMS.db` file in the repository, change the URI in `app.py` to `sqlite:///instance/HMS.db`.
- The `SECRET_KEY` is hard-coded in `app.py`. Replace it with an environment variable or a safer secret for any non-development use.

## Routes (minimal)
- `/` → `home.html`
- `/login` → `login.html`
- `/registration` → `registration.html`

## Developer tips
- To inspect the database, use DB Browser for SQLite or the `sqlite3` CLI on the `HMS.db` file created in the project root (or `instance/HMS.db` if you switch the URI).
- If you add or change models, either delete `HMS.db` and restart to recreate tables, or add a migration tool (recommended for continued development).

## Suggested improvements (low risk)
- Move `SECRET_KEY` into an environment variable and read it with `os.environ.get('SECRET_KEY')`.
- Add `requirements.txt` with pinned dependency versions.
- Add Flask-Migrate for safe schema evolution.

If you'd like, I can also add a `requirements.txt` and a short CONTRIBUTING or DEV section with common debugging commands. Any preferences? 

