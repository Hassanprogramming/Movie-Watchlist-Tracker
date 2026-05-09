import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from sqlalchemy.future import select
from src.models.entities.user_entity import UserEntity
from src.common.database.database import get_db_session

scenarios("../authentication.feature")

# -------------------- GIVEN --------------------
@pytest.mark.asyncio
@given(parsers.parse('a user exists with email "{email}" and password "{password}"'))
async def existing_user(email, password, app):
    """
    Create user in DB if not exists.
    """
    if not password:
        password = "Password123!"  # default
    async for session in app.dependency_overrides[get_db_session]():
        result = await session.execute(select(UserEntity).where(UserEntity.email == email))
        user = result.scalar_one_or_none()
        if not user:
            user = UserEntity(email=email, password=password)
            session.add(user)
            await session.commit()
            await session.refresh(user)
        return user

# -------------------- WHEN --------------------
@pytest.mark.asyncio
@when(parsers.parse('I register with email "{email}" and password "{password}"'))
async def register_user(client, context, email, password):
    response = await client.post("/auth/register", json={"email": email, "password": password})
    context["register_response"] = response


@pytest.mark.asyncio
@when(parsers.parse('I login with email "{email}" and password "{password}"'))
async def login_user(client, context, email, password):
    response = await client.post("/auth/login", json={"email": email, "password": password})
    context["login_response"] = response


# -------------------- THEN --------------------
@pytest.mark.asyncio
@then(parsers.parse('I should receive a success message'))
async def check_success_message(context):
    response = context["register_response"]
    assert response.status_code == 201
    assert response.json()["message"] == "User registered successfully"


@pytest.mark.asyncio
@then(parsers.parse('I should get error "{error_message}"'))
async def check_error_message(context, error_message):
    response = context["register_response"]
    assert response.status_code == 400
    assert response.json()["detail"] == error_message


@pytest.mark.asyncio
@then(parsers.parse('I should receive a JWT token'))
async def check_jwt_token(context):
    response = context["login_response"]
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"