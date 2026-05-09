# Movie Watchlist Tracker - سطح Mid-Level

## 🚀 شروع سریع

از ArchiPy Boilerplate شروع کن و feature های Movie Watchlist رو اضافه کن:
```bash
git clone https://github.com/SyntaxArc/FastAPI-ArchiPy-Boilerplate.git movie-watchlist-api
cd movie-watchlist-api
make setup && make install-dev
```

---

## پروژه چیه؟

یه REST API حرفه‌ای برای مدیریت لیست فیلم‌های شخصی با معماری ArchiPy، JWT authentication، و BDD testing.

**چی باید بسازی:**
- سیستم احراز هویت (ثبت‌نام/لاگین با JWT)
- مدیریت لیست فیلم‌ها (CRUD operations)
- امتیاز‌دهی به فیلم‌های دیده‌شده
- آمارگیری از عادات فیلم‌دیدن
- تست‌های BDD با Behave

---

## ۱. معماری ArchiPy (30%)

### ساختار پروژه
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

### Dependency Injection
```python
# src/configs/containers.py
from dependency_injector import containers, providers

class Container(containers.DeclarativeContainer):
    config = providers.Configuration()
    
    # Database
    database = providers.Singleton(Database, url=config.database.url)
    
    # Repositories
    movie_repository = providers.Factory(
        MovieRepository,
        session_factory=database.provided.session
    )
    
    # Logics
    movie_logic = providers.Factory(
        MovieLogic,
        movie_repository=movie_repository
    )
```

**استفاده در Controller:**
```python
@router.post("/movies")
@inject
async def create_movie(
    dto: CreateMovieDTO,
    movie_logic: MovieLogic = Depends(Provide[Container.movie_logic]),
    current_user: User = Depends(get_current_user)
):
    return await movie_logic.create_movie(dto, current_user.user_uuid)
```

---

## ۲. دیتابیس و بهینه‌سازی (25%)

### Alembic Migrations
```bash
# ایجاد migration
alembic revision --autogenerate -m "initial schema"

# اجرای migration
alembic upgrade head
```
 
### Database Indexes
جدول `movies` باید این ایندکس‌ها رو داشته باشه:
```python
class MovieEntity(Base):
    __tablename__ = "movies"
    
    movie_uuid = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id = Column(PGUUID(as_uuid=True), ForeignKey("users.user_uuid"), index=True)
    title = Column(String(255), nullable=False)
    genre = Column(String(100), index=True)
    status = Column(SQLEnum(MovieStatusType), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Composite index
    __table_args__ = (
        Index('idx_user_status', 'user_id', 'status'),
    )
```

### Query Optimization
```python
# استفاده از joinedload برای جلوگیری از N+1
async def find_by_user(self, user_id: UUID) -> List[MovieEntity]:
    query = select(MovieEntity).where(MovieEntity.user_id == user_id)
    result = await session.execute(query)
    return result.scalars().all()
```

---

## ۳. JWT Authentication (20%)

### اندپوینت‌های احراز هویت
```
POST /api/v1/auth/register    - ثبت‌نام
POST /api/v1/auth/login       - لاگین (دریافت tokens)
POST /api/v1/auth/refresh     - تمدید access token
GET  /api/v1/auth/me          - اطلاعات کاربر
```

### جدول Users
```python
class UserEntity(Base):
    __tablename__ = "users"
    
    user_uuid = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
```

### Token Configuration
- **Access Token:** 15 دقیقه اعتبار
- **Refresh Token:** 7 روز اعتبار
- Password hashing با **bcrypt**
- همه اندپوینت‌های `/movies/*` نیاز به authentication دارن

---

## ۴. BDD Testing با Behave (20%)

### ساختار تست‌ها
```
features/
├── authentication.feature
├── movie_management.feature
├── movie_rating.feature
└── steps/
    ├── auth_steps.py
    ├── movie_steps.py
    └── common_steps.py
```

### مثال Feature File
```gherkin
# features/movie_rating.feature
Feature: Movie Rating
  As a user
  I want to rate movies I've watched
  So that I can track my opinions

  Background:
    Given I am logged in as "user@test.com"
    And I have a movie "The Matrix" with status "watched"

  Scenario: Rate a watched movie
    When I rate "The Matrix" with 5 stars
    Then the movie rating should be 5

  Scenario: Cannot rate unwatched movie
    Given I have a movie "Inception" with status "want_to_watch"
    When I try to rate "Inception" with 5 stars
    Then I should get error "Can only rate watched movies"

  Scenario: Invalid rating
    When I try to rate "The Matrix" with 6 stars
    Then I should get error "Rating must be between 1 and 5"
```

**الزامات:**
- حداقل **15 scenario** مختلف
- پوشش همه use case های اصلی
- Integration test با database (SQLite in-memory)

---

## اندپوینت‌های API

### Movies
```
POST   /api/v1/movies                    # ایجاد فیلم
GET    /api/v1/movies                    # لیست (با فیلتر: status, genre, rating)
GET    /api/v1/movies/{id}               # جزئیات
PUT    /api/v1/movies/{id}               # ویرایش
PATCH  /api/v1/movies/{id}/status        # تغییر وضعیت
PATCH  /api/v1/movies/{id}/rating        # امتیازدهی
DELETE /api/v1/movies/{id}               # حذف
GET    /api/v1/movies/stats              # آمار کلی
```

 
 
---

## معیارهای ارزیابی

| بخش | وزن | جزئیات |
|-----|-----|--------|
| **Architecture** | 30% | ساختار ArchiPy، DI صحیح، جداسازی لایه‌ها |
| **Database** | 25% | Migrations، Indexes، Query optimization |
| **Security** | 20% | JWT authentication کامل، Authorization |
| **Testing** | 20% | حداقل 15 scenario BDD، Integration tests |
| **Code Quality** | 5% | Type hints، Clean code، Error handling |

---

## چی باید تحویل بدی؟

1. **کد کامل** روی GitHub
2. **README.md** با:
   - نحوه setup و اجرا
   - مستندات API
   - توضیح معماری PlantUML
3. **تست‌های BDD** قابل اجرا با `behave features/`
4. **Docker setup** که با `docker-compose up` اجرا بشه
5. **Migrations** که با `alembic upgrade head` اجرا بشن

---

## Bonus Points (اختیاری)
- [ ] استفاده ی حداکثری از Archipy
- [ ] Redis برای caching آمار
- [ ] GitHub Actions برای CI/CD
- [ ] Soft delete
- [ ] API rate limiting
- [ ] Structured logging

---

## منابع

- **ArchiPy Boilerplate:** https://github.com/SyntaxArc/FastAPI-ArchiPy-Boilerplate
- **Behave Docs:** https://behave.readthedocs.io/
- **FastAPI Best Practices:** https://github.com/zhanymkanov/fastapi-best-practices

موفق باشی! 🚀
