
[![Python](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.103.2-green)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue)](https://www.postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.25-orange)](https://www.sqlalchemy.org/)

A fully asynchronous FastAPI backend for managing movies, watchlists, and user management. Optimized for async queries with PostgreSQL and SQLAlchemy.  

---

## 📝 Features

- JWT authentication & role-based access control (`user`, `admin`)  
- Async CRUD operations for movies  
- Movie filtering by status and genre and title and rate
- Movie rating and status updates  
- Movie statistics per user  
- Async SQLAlchemy 2.0 with PostgreSQL  
- Alembic migrations  
- Eager loading using `joinedload` to prevent N+1 queries  
- Modular, maintainable project structure  

---

## 📂 Project Structure

```
src/
|
├── common/
│   ├── database/
│   │   ├── base.py/
|   |   |__ session.py
|   |   |
│   │   └── database.py/
│   │
│   ├── exceptions/
│   │   ├── auth_exceptions.py
│   │   └── bae.py
│   │   └── handlers.py
│   │   └── movie_exceptions.py
│   └── security/
│       └── dependencies.py
│       └── jwt.py
│       └── password.py
│       └── permissions.py
|
├── configs/                    # DI Container & Config
│   ├── containers.py          # Dependency injection setup
│   ├── dispatcher.py          # FastAPI app creation
│   └── runtime_config.py      
│
├── controllers/               # API Endpoints (FastAPI)
│   ├── auth/v1/
│   │   └── auth_controller.py
│   └── movie/v1/
│       └── movie_controller.py
│
├── logics/                    # Business Logic
│   ├── auth/
│   │   └── auth_logic.py
│   └── movie/
│       └── movie_logic.py
├── mappers/
│   ├── movie_mappers.py
│
|___ scripts/ seed_roles.py
|
├── models/
│   ├── dtos/                 # Data Transfer Objects
│   │   ├── auth/
│   │   │   ├── domain/v1/    # For logic layer
│   │   │   └── repository/   # For repository layer
│   │   └── movie/
│   │       ├── domain/v1/
│   │       └── repository/
│   ├── entities/             # SQLAlchemy Models
│   │   ├── user_entity.py
│   │   └── movie_entity.py
│   └── types/                # Enums
│       └── movie_status_type.py
│
└── repositories/             # Data Access
    ├── auth/
    │   ├── adapters/
    │   │   └── user_postgres_adapter.py
    │   └── user_repository.py
    └── movie/
        ├── adapters/
        │   └── movie_postgres_adapter.py
        └── movie_repository.py

migrations/                   # Alembic migrations
features/                     # BDD tests (Behave)
manage.py                     # Entry point
```


## ⚡ Installation

1. Clone the repository:

```bash
git clone https://github.com/Hassanprogramming/Movie-Watchlist-Tracker.git
cd movie_watchlist_tracker
````

2. Create a virtual environment:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set environment variables:

```bash
export DATABASE_URL="postgresql+asyncpg://postgres:postgres@localhost:5432/movie_db"
export JWT_SECRET="your_jwt_secret_here"
export JWT_ALGORITHM="HS256"
```

# the .env example
```
APP_NAME=Movie Watchlist API
APP_VERSION=1.0.0
APP_ENV=development

HOST=0.0.0.0
PORT=8000

DEBUG=false

DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost/movie_db

JWT_SECRET=your_jwt_secret_here
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60

REDIS_URL=redis://localhost:6379/0
```

---

## 🛠 Database Setup

1. Create PostgreSQL database:

```sql
CREATE DATABASE movie_db;
```

2. Run Alembic migrations:

```bash
alembic upgrade head
```

3. Seed roles and permissions (didn't completely setup the RBAC):

```bash
python -m src.scripts.seed_roles
```

---

## 🚀 Running the App

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```
## 🚀 Running the App with docker / docker compose
```bash
docker compose build

docker compose up -d
```
API docs:

* OpenAPI: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🔑 Authentication

* JWT-based authentication
* Header: `Authorization: Bearer <token>`
* Current user available via `get_current_user` dependency

---

## 🎯 Endpoints

### Movies

| Method | Path                        | Description                            |
| ------ | --------------------------- | -------------------------------------- |
| POST   | `/controllers/movie/v1/`                  | Create a new movie                     |
| GET    | `/controllers/movie/v1/`                  | List movies (filtered by status/genre) |
| GET    | `/controllers/movie/v1/{movie_id}`        | Get a single movie                     |
| PUT    | `/controllers/movie/v1/{movie_id}`        | Update movie                           |
| PATCH  | `/controllers/movie/v1/{movie_id}/status` | Update movie status                    |
| PATCH  | `/controllers/movie/v1/{movie_id}/rating` | Rate a movie                           |
| DELETE | `/controllers/movie/v1/{movie_id}`        | Delete a movie                         |
| GET    | `/controllers/movie/v1/stats`             | Get movie statistics for current user  |

### auth
```
POST /controllers/auth/v1/register   - ثبت‌نام
POST /controllers/auth/v1/login       - لاگین (دریافت tokens)
POST /controllers/auth/v1/refresh     - تمدید access token
GET  /controllers/auth/v1/me          - اطلاعات کاربر
```

---

## 💾 Data Models

### UserEntity

* `id`, `username`, `email`, `password`
* `movies` relationship (eager-loaded)
* Role relationship for RBAC (didn't completely implement)

### MovieEntity

* `id`, `user_id`, `title`, `genre`, `status`, `created_at`
* `user` relationship (eager-loaded)
* Indexes for fast filtering on `user_id` and `(user_id, status)`

### RoleEntity / PermissionEntity

* Role-based access control
* Many-to-many `role_permissions` association

---

## 🔧 Example Requests

### Create a movie

```bash
POST /controllers/movie/v1/
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Inception",
  "genre": "Sci-Fi",
}
```

### Filter movies

```bash
GET /controllers/movie/v1/?status=WATCHED&genre=Sci-Fi
Authorization: Bearer <token>
```

### Update movie status

```bash
PATCH /controllers/movie/v1/{movie_id}/status
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "watched"
}
```

### Rate a movie

```bash
PATCH /controllers/movie/v1/{movie_id}/rating
Authorization: Bearer <token>
Content-Type: application/json

{
  "rating": 4.5
}
```

---

## 🧪 Testing

1. Set up a test database: `DATABASE_URL_TEST` (the test database implemented inside the confest in root project)
2. Run tests:

```bash
pytest features/ --asyncio-mode=auto -v
```
---
