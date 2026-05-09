import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from src.configs.dispatcher import create_app
from src.common.database.base import Base
from src.common.database.database import get_db_session

# -----------------------
# Async SQLite test DB
# -----------------------
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

engine = create_async_engine(TEST_DATABASE_URL, future=True, echo=False)
AsyncTestingSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Override get_db for tests
async def override_get_db():
    async with AsyncTestingSessionLocal() as session:
        yield session

# -----------------------
# App fixture
# -----------------------
@pytest.fixture
async def app():
    app = create_app()
    app.dependency_overrides[get_db_session] = override_get_db

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield app

    # Drop tables after tests
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

# -----------------------
# HTTP client fixture
# -----------------------
@pytest.fixture
async def client(app):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac