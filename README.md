# Class Assignment Help

Class Assignment Help is an educational support platform where students can explore academic services, check pricing, submit assignment requirements and track their requests. It is built with Python and Django.

## Week 1: Project initialization and folder structure

- Created the Django project and separate apps
- Added a shared base template
- Configured templates, static files and media uploads
- Added a custom customer model with a contact number

## Apps

| App | Purpose |
|-----|---------|
| content | Public website |
| accounts | Customer accounts |
| orders | Assignment orders |
| dashboard | Admin dashboard |
| payments | Payments |
| contacts | Contact enquiries |

## Technology

- Python, Django
- HTML, CSS, JavaScript, Bootstrap
- SQLite

## Setup (Windows)

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file next to `manage.py`:

```
SECRET_KEY=your-own-secret-key
DEBUG=True
```

Run the project:

```
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/