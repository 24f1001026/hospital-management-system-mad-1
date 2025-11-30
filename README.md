# Hospital Management System (HMS)

Lightweight Flask-based Hospital Management System built as a diploma project. It provides basic admin/doctor/patient user flows to manage departments, doctors, patients and appointments using SQLite.

**Quick facts**
- Language: Python 3
- Framework: Flask
- Database: SQLite (SQLAlchemy)
- Entry point: `app.py`

## Features
- Admin: create / edit / delete departments, doctors and patients; view dashboard metrics
- Doctor: (basic) dashboard view
- Patient: register/login and access patient dashboard
- Authentication: password hashing using Werkzeug
- Templates: Jinja2 HTML templates in `templates/`

## Prerequisites
- Python 3.8+ installed
- Recommended: create a virtual environment

## Install & Run (development)
1. Open a terminal and create a virtual environment (optional but recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies (you may only need `Flask` and `Flask-SQLAlchemy` depending on your environment):

```powershell
pip install Flask Flask-SQLAlchemy
```

3. Run the application from the project root:

```powershell
python app.py
```

4. Open a browser to `http://127.0.0.1:8000/`

The app will run in debug mode (see `app.py`) and an initial admin user is created automatically with username `Ayush30` and password `admin123` (password is hashed in the DB).

## Project Structure
- `app.py` - Flask application and route handlers
- `models.py` - SQLAlchemy models and database schema
- `templates/` - Jinja2 HTML templates (login, registration, dashboards, CRUD forms)
- `instance/` - (optional) runtime instance files like SQLite DB

## Important Notes & Common Issues
- Keys and field names must match between templates and the handlers. If you see `KeyError` exceptions, check the traceback to find which key is missing, then verify the corresponding form `name="..."` or `session` key exists.
- Login roles in templates and code must match. The login `<select>` options send values — ensure your view compares the same strings (for example: `doctor` vs `doctors`).
- Session keys: some routes read `session['user_id']` directly. Make sure the user is logged in (session set by login) before POST requests that reference `session['user_id']`, otherwise a `KeyError` will be raised.
- There are a few typos in route decorators and duplicate route names in the code (these are logic/maintenance issues; they don't prevent a developer from running the app but can cause unexpected behavior).

## Extending & Testing
- Add unit tests using `pytest` and test client for Flask.
- Add role-based decorators to protect admin-only routes.
- Switch to a production-ready server (Gunicorn) and a more robust DB (Postgres) for production use.

## Troubleshooting
- If templates do not render expected fields, open the relevant HTML file in `templates/` and confirm the `name` attributes match keys used in `request.form[...]` calls.
- For missing session keys, log the `session` contents (temporarily) or ensure login completed successfully.

## Contact / Author
Project created as a diploma submission. For issues, open a ticket or inspect the source in this repository.

---
If you'd like, I can also:
- run the app and capture the runtime traceback to pinpoint a `KeyError`, or
- produce a short checklist of fixes (without changing code) to eliminate the common KeyError sources.

