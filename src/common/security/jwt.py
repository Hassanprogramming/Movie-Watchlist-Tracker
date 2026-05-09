from datetime import datetime, timedelta
from jose import jwt
from src.configs.runtime_config import get_runtime_config

config = get_runtime_config()

SECRET_KEY = config.JWT_SECRET
ALGORITHM = config.JWT_ALGORITHM

ACCESS_TOKEN_EXPIRE_MINUTES = config.JWT_EXPIRE_MINUTES
REFRESH_TOKEN_EXPIRE_DAYS = config.JWT_EXPIRE_REFRESH_TOKEN_DAYS


def create_access_token(data: dict) -> str:
    """
    Create a JWT access token (short-lived)
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def create_refresh_token(data: dict) -> str:
    """
    Create a JWT refresh token (long-lived)
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    """
    Decode an access token
    """
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])


def decode_refresh_token(token: str) -> dict:
    """
    Decode a refresh token
    """
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])