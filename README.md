# Job Application Tracker

A Django web app to track job applications: company, role, location, status, date applied and notes. Each user signs up, logs in and sees only their own applications.

**Live demo:** https://sadhana1926.pythonanywhere.com

## Features

- Sign up, log in and log out
- Add, view, edit and delete job applications (full CRUD)
- Each user sees only their own jobs
- Date applied cannot be in the future (checked in the browser and on the server)
- Responsive design with Bootstrap 5
- Deployed on PythonAnywhere with WhiteNoise for static files

## REST API

Built with Django REST Framework. Login is required, and each user can only access their own jobs.

| Method | Address | What it does |
|--------|---------|--------------|
| GET | /api/applications/ | List all my jobs |
| POST | /api/applications/ | Add a job |
| GET | /api/applications/<id>/ | Show one job |
| PATCH | /api/applications/<id>/ | Edit a job |
| DELETE | /api/applications/<id>/ | Delete a job |

## Tech stack

Python, Django, SQLite, HTML, Bootstrap 5, Git, PythonAnywhere

## Screenshots

### Login
![login.png](screenshots/login.png)

### Sign up
![sign_up.png](screenshots/sign_up.png)

### Job list
![list.png](screenshots/list.png)

### Add job
![add.png](screenshots/add.png)

## Run it locally

```
git clone https://github.com/sadhana1926/job-tracker.git
cd job-tracker
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000



