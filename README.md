# Mockup Generator API

API for generating t-shirt mockups with custom text using Django, Celery, and Redis.
https://img.shields.io/badge/Django-4.2-green
https://img.shields.io/badge/DRF-3.14-blue
https://img.shields.io/badge/Celery-5.3-yellow
https://img.shields.io/badge/Redis-5.0-red


## Features
- Mockup Generation - Create t-shirt images with custom text

- 4 T-shirt Colors - White, Black, Blue, Yellow

- Async Processing - Using Celery and Redis

- File Management - Image upload and storage

- Clean API - RESTful design with DR

## Advanced Features

-Swagger Documentation - Auto-generated API docs

-JWT Authentication - Token-based authentication

-Pagination - Results pagination

-Search - Search through history

## Project Architecture

Mockup Generator
├──  Django + DRF (Backend)
├──  Celery (Task Queue)
├──  Redis (Message Broker)
├──  Pillow (Image Processing)
└──  SQLite (Database)

## Project Structure

mockup_project/
├── generator/                 # Main app
│   ├── models.py             # Database models
│   ├── views.py              # API views
│   ├── serializers.py        # DRF serializers
│   ├── tasks.py              # Celery tasks
│   ├── urls.py               # API routes
│   └── admin.py              # Admin panel
├── mockup_project/           # Project settings
│   ├── settings.py           # Django settings
│   ├── celery.py             # Celery configuration
│   └── urls.py               # Main URLs
├── base_tshirts/             # Base t-shirt images
├── media/mockups/            # Generated images
└── requirements.txt          # Required libraries

## Project Installation

- Clone the project
git clone <repository-url>
cd cusmetic

- Create virtual environment
python -m venv venv

- Activate virtual environment
venv\Scripts\activate

-Install dependencies
pip install -r requirements.txt

## Database Setup
- Create migrations
python manage.py makemigrations

- Apply migrations
python manage.py migrate

- Create admin user
python manage.py createsuperuser

## Run Services
- Terminal 1: Django Server
python manage.py runserver

- Terminal 2: Celery Worker
celery -A mockup_project worker --pool=solo -l info

- Terminal 3: Redis (if not running as service)
redis-server

## Installation

1. pip install -r requirements.txt
2. python manage.py migrate
3. redis-server
4. celery -A mockup_project worker --pool=solo -l info
5. python manage.py runserver

## API Endpoints
- POST /api/v1/mockups/generate/
Request Body:
{
    "text": "Your custom text",
    "font": "arial",
    "text_color": "#FF0000",
    "shirt_color": ["white", "black", "blue", "yellow"]
}
Response:
{
    "task_id": "uuid-string",
    "status": "PENDING",
    "message": "Image generation started"
}

## Check Task Status
- GET /api/v1/mockups/{task_id}/status/
Response:
{
    "id": "uuid-string",
    "status": "COMPLETED",
    "results": [
        {
            "image_url": "http://127.0.0.1:8000/media/mockups/tshirt_white_uuid.png",
            "created_at": "2025-11-02T11:22:21.627324Z"
        }
    ]
}
## Mockup History
- GET /api/v1/mockups/history/
Response:
{
    "count": 25,
    "next": "http://127.0.0.1:8000/api/v1/mockups/history/?page=2",
    "previous": null,
    "results": [
        {
            "id": "uuid-string",
            "text": "Sample text",
            "image_url": "http://127.0.0.1:8000/media/mockups/tshirt_white_uuid.png",
            "font": "arial",
            "text_color": "#000000",
            "shirt_color": "white",
            "created_at": "2025-11-02T11:22:21.627324Z"
        }
    ]
}

## Authentication
Get Token

-POST / api/token
{
    "username": "your_username",
    "password": "your_password"
}
Use Token

Authorization: Bearer your_jwt_token_here


## Developer
Name: [Zahradamirchilo]

Email: [za.damirchilo@gmail.com]

GitHub: [github.com/zahrajws]


## Acknowledgments
Django - Web framework

Django REST Framework - API construction

Celery - Task queue

Redis - Message broker

Pillow - Image processing









⭐ If you like this project, give it a star!

