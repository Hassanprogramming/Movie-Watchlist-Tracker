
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
│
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
git clone <repo-url>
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

3. Seed roles and permissions:

```bash
python -m src.scripts.seed_roles
```

---

## 🚀 Running the App

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

API docs:

* OpenAPI: [http://localhost:8000/docs](http://localhost:8000/docs)
* ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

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
| POST   | `/movies/`                  | Create a new movie                     |
| GET    | `/movies/`                  | List movies (filtered by status/genre) |
| GET    | `/movies/{movie_id}`        | Get a single movie                     |
| PUT    | `/movies/{movie_id}`        | Update movie                           |
| PATCH  | `/movies/{movie_id}/status` | Update movie status                    |
| PATCH  | `/movies/{movie_id}/rating` | Rate a movie                           |
| DELETE | `/movies/{movie_id}`        | Delete a movie                         |
| GET    | `/movies/stats`             | Get movie statistics for current user  |

---

## 💾 Data Models

### UserEntity

* `id`, `username`, `email`, `password`
* `movies` relationship (eager-loaded)
* Role relationship for RBAC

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
POST /movies/
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Inception",
  "genre": "Sci-Fi",
  "status": "WATCHING"
}
```

### Filter movies

```bash
GET /movies/?status=WATCHED&genre=Sci-Fi
Authorization: Bearer <token>
```

### Update movie status

```bash
PATCH /movies/{movie_id}/status
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "COMPLETED"
}
```

### Rate a movie

```bash
PATCH /movies/{movie_id}/rating
Authorization: Bearer <token>
Content-Type: application/json

{
  "rating": 4.5
}
```

---

## 🧪 Testing

1. Set up a test database: `DATABASE_URL_TEST`
2. Run tests:

```bash
pytest tests/ -v
```

---

## ✅ Best Practices

* Async queries with `AsyncSession`
* Eager-loading relationships to avoid N+1 queries (`joinedload`)
* Repository pattern for separation of concerns
* DI container for logic injection
* JWT authentication for security
* Proper indexing for efficient filters

---

## 🔮 Future Enhancements

* Pagination on movie lists
* Admin endpoints for roles/permissions management
* Movie recommendations and watch history
* Dockerized deployment
* Background tasks with Celery for notifications

---
