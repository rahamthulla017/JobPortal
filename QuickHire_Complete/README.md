# QuickHire - Job Portal API

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run migrations: `python manage.py migrate`
3. Create superuser: `python manage.py createsuperuser`
4. Run server: `python manage.py runserver`

## API Endpoints

- POST /api/auth/register/ - Register
- POST /api/auth/token/ - Login
- GET /api/jobs/ - List jobs
- POST /api/jobs/ - Create job
- GET /api/applications/ - List applications
- POST /api/applications/ - Create application

## Admin

Access at: http://127.0.0.1:8000/admin/
