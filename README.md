# 💰 Finance Tracker API

- 🇬🇧 English | 🇷🇺 [Русский](README.ru.md)

REST API for personal finance tracking built with Django + Django REST Framework + PostgreSQL.

The project allows users to manage income and expense transactions, organize them into categories, and view financial analytics.

---

## 🚀 Features

- JWT authentication (login / refresh tokens)
- Category management (income / expense)
- Transaction CRUD
- Automatic transaction type assignment from category
- Filtering by:
  - type (income / expense)
  - category
  - date range
- Search by description
- Analytics endpoints:
  - total income / expense / balance
  - statistics by category
  - statistics by month
- Pagination
- User-based data isolation (each user sees only their data)
- Dockerized setup with Nginx + Gunicorn (production-ready)

---

## 🧱 Tech Stack

- Python 3.x
- Django 6
- Django REST Framework
- PostgreSQL
- SimpleJWT
- django-filter

---

## 🔐 Authentication

This project uses JWT authentication.

### Get token:
```
POST /api/token/
```
```json
{
  "username": "user",
  "password": "password"
}
```

### Refresh token:
```
POST /api/token/refresh/
```

---

## 📂 API Endpoints

### Categories
```
GET     /api/categories/
POST    /api/categories/
GET     /api/categories/{id}/
PATCH   /api/categories/{id}/
DELETE  /api/categories/{id}/
```

### Transactions
```
GET     /api/transactions/
POST    /api/transactions/
GET     /api/transactions/{id}/
PATCH   /api/transactions/{id}/
DELETE  /api/transactions/{id}/
```

### Filters
```
/api/transactions/?type=income
/api/transactions/?category=1
/api/transactions/?date_from=2026-01-01&date_to=2026-01-31
```

### Search
```
/api/transactions/?search=food
```

---

## 📊 Analytics

### 1. Overall stats
```
GET /api/transactions/stats/
```

```json
{
  "total_income": 5000,
  "total_expense": 3200,
  "balance": 1800
}
```

### 2. Stats by category
```
GET /api/transactions/stats_by_category/
```

```json
[
  {
    "category__name": "Food",
    "type": "expense",
    "total": -500
  },
  {
    "category__name": "Salary",
    "type": "income",
    "total": 3000
  }
]
```

### 3. Stats by month
```
GET /api/transactions/stats_by_month/
```

```json
[
  {
    "month": "2026-01",
    "total": 1500
  }
]
```

---

## ⚡ Quick Start (Docker)

```bash
git clone <repo>
cd finance_tracker_api
cp .env.example .env
docker-compose up --build
```

Once running:
- API: http://localhost:8000
- Admin panel: http://localhost/admin (via Nginx)

---

## 🐳 Docker Setup

The project is fully dockerized and runs via Docker Compose.

### Services

- `web` — Django + Gunicorn
- `db` — PostgreSQL
- `nginx` — reverse proxy + static files

### Run

```bash
docker-compose up --build
```

### Static files

Collected automatically on container startup:

```bash
python manage.py collectstatic --noinput
```

### Stop

```bash
docker-compose down
```

---

## ⚙️ Installation (without Docker)

```bash
git clone <repo>
cd finance_tracker_api
```

### Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # mac/linux
venv\Scripts\activate     # windows
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Apply migrations
```bash
python manage.py migrate
```

### Create superuser
```bash
python manage.py createsuperuser
```

### Run server
```bash
python manage.py runserver
```

---

## 🧠 Design Decisions

- Categories are bound to a fixed type (income/expense) to ensure data consistency
- Transaction type is derived from category, not set manually
- Analytics are computed at the database level using Django ORM (`annotate` / `aggregate`)
- Business logic is separated into a service layer (`services/transactions.py`)

---

## 📌 Future Improvements

- Redis caching for analytics endpoints to improve performance
- Advanced filtering using custom django-filter filters
- Graph-ready endpoints for frontend dashboard integration

---

## 👤 Author

Built as a backend portfolio project to demonstrate:

- REST API design with Django REST Framework
- Working with Django ORM (filtering, aggregation, annotation)
- Separation of business logic into service layer
- JWT authentication and user-based permissions
- Real-world API structure with analytics and filtering

---

## 📄 env.example
```
# Database
DB_NAME=finance_tracker
DB_USER=task_user
DB_PASSWORD=password
DB_HOST=db
DB_PORT=5432

# Django
SECRET_KEY=your-secret-key
DEBUG=True
```
