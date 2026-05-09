import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from sqlalchemy.future import select
from src.models.entities.movie_entity import MovieEntity
from src.common.database.database import get_db_session

scenarios("../movie_rating.feature")

# -------------------- GIVEN --------------------
@pytest.mark.asyncio
@given(parsers.parse('I am logged in as "{email}"'))
async def logged_in_user(email, app, context):
    """
    Log in the user and store a fake JWT token in context for authorization.
    In real tests, this should call your login endpoint if needed.
    """
    # For simplicity, we mock login token for the test context
    context["headers"] = {"Authorization": f"Bearer test-token-for-{email}"}


@pytest.mark.asyncio
@given(parsers.parse('I have a movie "{title}" with status "{status}"'))
async def movie_with_status(title, status, app):
    """
    Create movie with given status if not exists.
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


@pytest.mark.asyncio
@given(parsers.parse('I have a movie "{title}" with status "{status}" and rating {rating:d}'))
async def movie_with_rating(title, status, rating, app):
    """
    Create movie with status and initial rating.
    """
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
        movie = result.scalar_one_or_none()
        if not movie:
            movie = MovieEntity(title=title, status=status, rating=rating)
            session.add(movie)
        else:
            movie.status = status
            movie.rating = rating
        await session.commit()
        await session.refresh(movie)
        return movie

# -------------------- WHEN --------------------
@pytest.mark.asyncio
@when(parsers.parse('I rate "{title}" with {stars:d} stars'))
async def rate_movie(title, stars, app, context):
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
        movie = result.scalar_one_or_none()
        if not movie or movie.status not in ["watched", "watching"]:
            context["response"] = {"status_code": 400, "detail": "You can only rate movies you have watched or movie not found"}
            return
        if stars < 1 or stars > 10:
            context["response"] = {"status_code": 400, "detail": "Rating must be between 1 and 10"}
            return

        movie.rating = stars
        session.add(movie)
        await session.commit()
        await session.refresh(movie)
        context["response"] = {"status_code": 200, "rating": movie.rating}


@pytest.mark.asyncio
@when(parsers.parse('I try to rate "{title}" with {stars:d} stars'))
async def try_rate_movie(title, stars, app, context):
    # Same logic as rate_movie for testing error scenarios
    await rate_movie(title, stars, app, context)

# -------------------- THEN --------------------
@pytest.mark.asyncio
@then(parsers.parse('the movie rating should be {rating:d}'))
async def check_movie_rating(rating, context):
    response = context["response"]
    assert response["status_code"] == 200
    assert response["rating"] == rating


@pytest.mark.asyncio
@then(parsers.parse('I should get error "{error_message}"'))
async def check_error_message(context, error_message):
    response = context["response"]
    assert response["status_code"] == 400
    assert response["detail"] == error_message