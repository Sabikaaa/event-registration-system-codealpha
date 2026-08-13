# Event Registration System
A backend API for managing events and user registrations, built with Django and Django REST Framework.

## Features
- Create and browse events
- Register for events with duplicate-registration and capacity checks
- View and cancel your own registrations
- Token-based authentication
- Django admin panel for event organizers

## Tech Stack
- Python
- Django
- Django REST Framework
- SQLite

## Setup
cd event-registration-system-django
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

## API Endpoints
| Action | Method | URL |
|---|---|---|
| List events | GET | `/api/events/` |
| Event detail | GET | `/api/events/<id>/` |
| Create event | POST | `/api/events/` |
| Register for event | POST | `/api/events/<id>/register/` |
| View my registrations | GET | `/api/registrations/` |
| Cancel registration | POST | `/api/registrations/<id>/cancel/` |
| Get auth token | POST | `/api/token-auth/` |

## Author
Sabika Abbas
