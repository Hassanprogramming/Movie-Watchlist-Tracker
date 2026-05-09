from src.common.exceptions.base import AppException


class InvalidCredentialsException(AppException):
    def __init__(self):
        super().__init__(
            message="Invalid email or password",
            status_code=401
        )


class UserNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            message="User not found",
            status_code=404
        )