import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from sqlalchemy.future import select
from src.models.entities.movie_entity import MovieEntity
from src.common.database.database import get_db_session

scenarios("../movie_search.feature")

# -------------------- GIVEN --------------------
@pytest.mark.asyncio
@given(parsers.parse('movies exist: {titles}'))
async def movies_exist(titles, app):
    """
    Create multiple movies from a comma-separated list.
    """
    async for session in app.dependency_overrides[get_db_session]():
        for title in [t.strip().strip('"') for t in titles.split(",")]:
            result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
            movie = result.scalar_one_or_none()
            if not movie:
                movie = MovieEntity(title=title, status="planned")
                session.add(movie)
        await session.commit()

# -------------------- GIVEN --------------------
@pytest.mark.asyncio
@given(parsers.parse('movies exist:'))
async def movies_exist_table(app, context, request):
    """
    Create movies from a table with columns: title, status
    """
    # pytest-bdd provides the table as request.param in scenario outlines or examples
    # In our case, we manually parse the docstring table
    # Extract the docstring table from the feature file
    table = getattr(request, 'param', None)
    if table is None:
        # fallback: parse manually from request.node for table text
        feature_text = request.node.function.__doc__
        if feature_text:
            lines = feature_text.strip().splitlines()
            table = [line.strip().split("|")[1:-1] for line in lines if "|" in line]
            # convert to dicts
            table = [{"title": t[0].strip(), "status": t[1].strip()} for t in table]

    async for session in app.dependency_overrides[get_db_session]():
        for row in table:
            title = row['title']
            status = row.get('status', 'planned')
            result = await session.execute(select(MovieEntity).where(MovieEntity.title == title))
            movie = result.scalar_one_or_none()
            if not movie:
                movie = MovieEntity(title=title, status=status)
                session.add(movie)
            else:
                movie.status = status
        await session.commit()

# -------------------- WHEN --------------------
@pytest.mark.asyncio
@when(parsers.parse('I search for "{title}"'))
async def search_movie(title, app, context):
    """
    Search a movie by title.
    """
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(
            select(MovieEntity).where(MovieEntity.title.ilike(f"%{title}%"))
        )
        movies = result.scalars().all()
        context['response'] = movies

@pytest.mark.asyncio
@when('I list all movies')
async def list_all_movies(app, context):
    """
    List all movies.
    """
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity))
        movies = result.scalars().all()
        context['response'] = movies

@pytest.mark.asyncio
@when(parsers.parse('I filter movies by status "{status}"'))
async def filter_movies_by_status(status, app, context):
    """
    Filter movies by status.
    """
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(MovieEntity).where(MovieEntity.status == status))
        movies = result.scalars().all()
        context['response'] = movies

# -------------------- THEN --------------------
@pytest.mark.asyncio
@then(parsers.parse('I should see "{title}"'))
async def check_movie_in_response(title, context):
    movies = context['response']
    titles = [movie.title for movie in movies]
    assert title in titles

@pytest.mark.asyncio
@then(parsers.parse('I should see {count:d} movies'))
async def check_movies_count(count, context):
    movies = context['response']
    assert len(movies) == count