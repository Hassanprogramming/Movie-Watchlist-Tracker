import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from sqlalchemy.future import select
from src.models.entities.movie_entity import MovieEntity
from src.common.database.database import get_db_session

scenarios("../movie_management.feature")

# -------------------- GIVEN --------------------
@pytest.mark.asyncio
@given(parsers.parse('a movie "{title}" exists'))
async def movie_exists(title, app):
    """
    Create movie in DB if not exists.
    """
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
        movie = result.scalar_one_or_none()
        if not movie:
            movie = MovieEntity(title=title, status="planned")
            session.add(movie)
            await session.commit()
            await session.refresh(movie)
        return movie

@pytest.mark.asyncio
@given(parsers.parse('a movie "{title}" exists with status "{status}"'))
async def movie_with_status(title, status, app):
    """
    Create movie in DB with specific status if not exists.
    """
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
        movie = result.scalar_one_or_none()
        if not movie:
            movie = MovieEntity(title=title, status=status)
            session.add(movie)
            await session.commit()
            await session.refresh(movie)
        else:
            movie.status = status
            await session.commit()
        return movie

# -------------------- WHEN --------------------
@pytest.mark.asyncio
@when(parsers.parse('I add a movie "{title}"'))
async def add_movie(title, client, context):
    response = await client.post("/controllers/movie/v1/", json={"title": title})
    context["response"] = response

@pytest.mark.asyncio
@when(parsers.parse('I update "{title}" status to "{status}"'))
async def update_movie_status(title, status, app, context):
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
        movie = result.scalar_one()
        response = await app.dependency_overrides["client"]().patch(
            f"/controllers/movie/v1/{movie.id}", json={"status": status}
        )
        context["response"] = response

@pytest.mark.asyncio
@when(parsers.parse('I delete movie "{title}"'))
async def delete_movie(title, app, context):
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
        movie = result.scalar_one()
        response = await app.dependency_overrides["client"]().delete(f"/controllers/movie/v1/{movie.id}")
        context["response"] = response

# -------------------- THEN --------------------
@pytest.mark.asyncio
@then(parsers.parse('the movie "{title}" should exist'))
async def check_movie_exists(title, context):
    response = context["response"]
    assert response.status_code in [200, 201]
    data = response.json()
    assert data["title"] == title

@pytest.mark.asyncio
@then(parsers.parse('the movie "{title}" should not exist'))
async def check_movie_not_exist(context):
    response = context["response"]
    assert response.status_code == 204

@pytest.mark.asyncio
@then(parsers.parse('the status of "{title}" should be "{status}"'))
async def check_movie_status(status, context):
    response = context["response"]
    assert response.status_code == 200
    assert response.json()["status"] == status

@pytest.mark.asyncio
@then(parsers.parse('I should get error "{error_message}"'))
async def check_error_message(context, error_message):
    response = context["response"]
    assert response.status_code >= 400
    assert error_message in response.json().get("detail", "")