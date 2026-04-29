# 💰 Finance Tracker API

- 🇷🇺 Русский | 🇬🇧 [English](README.md)

REST API для личного учёта финансов на базе Django + Django REST Framework + PostgreSQL.

Проект позволяет управлять доходами и расходами, группировать их по категориям и смотреть финансовую аналитику.

---

## 🚀 Возможности

- JWT-аутентификация (получение и обновление токенов)
- Управление категориями (доходы / расходы)
- CRUD операции с транзакциями
- Автоматическое определение типа транзакции из категории
- Фильтрация по:
  - типу (доход / расход)
  - категории
  - диапазону дат
- Поиск по описанию
- Аналитические эндпоинты:
  - общий доход / расход / баланс
  - статистика по категориям
  - статистика по месяцам
- Пагинация
- Изоляция данных по пользователю (каждый видит только свои данные)
- Контейнеризация через Docker + Nginx + Gunicorn (production-ready)

---

## 🧱 Стек технологий

- Python 3.x
- Django 6
- Django REST Framework
- PostgreSQL
- SimpleJWT
- django-filter

---

## 🔐 Аутентификация

Проект использует JWT-аутентификацию.

### Получить токен:
```
POST /api/token/
```
```json
{
  "username": "user",
  "password": "password"
}
```

### Обновить токен:
```
POST /api/token/refresh/
```

---

## 📂 Эндпоинты API

### Категории
```
GET     /api/categories/
POST    /api/categories/
GET     /api/categories/{id}/
PATCH   /api/categories/{id}/
DELETE  /api/categories/{id}/
```

### Транзакции
```
GET     /api/transactions/
POST    /api/transactions/
GET     /api/transactions/{id}/
PATCH   /api/transactions/{id}/
DELETE  /api/transactions/{id}/
```

### Фильтры
```
/api/transactions/?type=income
/api/transactions/?category=1
/api/transactions/?date_from=2026-01-01&date_to=2026-01-31
```

### Поиск
```
/api/transactions/?search=еда
```

---

## 📊 Аналитика

### 1. Общая статистика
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

### 2. Статистика по категориям
```
GET /api/transactions/stats_by_category/
```

```json
[
  {
    "category__name": "Еда",
    "type": "expense",
    "total": -500
  },
  {
    "category__name": "Зарплата",
    "type": "income",
    "total": 3000
  }
]
```

### 3. Статистика по месяцам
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

## ⚡ Быстрый старт (Docker)

```bash
git clone <repo>
cd finance_tracker_api
cp .env.example .env
docker-compose up --build
```

После запуска:
- API: http://localhost:8000
- Админка: http://localhost/admin (через Nginx)

---

## 🐳 Запуск через Docker

Проект полностью контейнеризирован и запускается через Docker Compose.

### Сервисы

- `web` — Django + Gunicorn
- `db` — PostgreSQL
- `nginx` — reverse proxy + отдача статики

### Запуск

```bash
docker-compose up --build
```

### Статика

Собирается автоматически при старте контейнера:

```bash
python manage.py collectstatic --noinput
```

### Остановка

```bash
docker-compose down
```

---

## ⚙️ Установка (без Docker)

```bash
git clone <repo>
cd finance_tracker_api
```

### Создать виртуальное окружение
```bash
python -m venv venv
source venv/bin/activate  # mac/linux
venv\Scripts\activate     # windows
```

### Установить зависимости
```bash
pip install -r requirements.txt
```

### Применить миграции
```bash
python manage.py migrate
```

### Создать суперпользователя
```bash
python manage.py createsuperuser
```

### Запустить сервер
```bash
python manage.py runserver
```

---

## 🧠 Архитектурные решения

- Категории привязаны к фиксированному типу (доход/расход) — это гарантирует целостность данных
- Тип транзакции наследуется от категории, не задаётся вручную
- Аналитика считается на уровне БД через Django ORM (`annotate` / `aggregate`)
- Бизнес-логика вынесена в сервисный слой (`services/transactions.py`)

---

## 📌 Планы по развитию

- Кэширование аналитических эндпоинтов через Redis
- Расширенная фильтрация с кастомными фильтрами django-filter
- Эндпоинты с данными для построения графиков на фронтенде

---

## 🎯 Цель проекта

Проект создан как портфельная backend-работа. Демонстрирует:

- Проектирование REST API на Django REST Framework
- Работу с Django ORM (фильтрация, агрегация, аннотации)
- Вынесение бизнес-логики в сервисный слой
- JWT-аутентификацию и разграничение доступа по пользователям
- Реальную структуру API с аналитикой и фильтрацией

---

## 📄 env.example
```
# Postgres
POSTGRES_DB=finance_tracker
POSTGRES_USER=task_user
POSTGRES_PASSWORD=password

# Django(База данных)
DB_NAME=finance_tracker
DB_USER=task_user
DB_PASSWORD=password
DB_HOST=db
DB_PORT=5432

SECRET_KEY=your-secret-key
DEBUG=True
```

