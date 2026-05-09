from src.common.exceptions.base import AppException

class RatingMovieException(AppException):
    def __init__(self, message: str = "Rating must be between 1 and 10"):
        super().__init__(
            message=message,
            status_code=400
        )

    @classmethod
    def rating_unwatched_movie(cls):
        return cls(message="You can only rate movies you have watched or movie not found")


class MovieNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            message="Movie not found",
            status_code=404
        )
        

class MovieAlreadyExistException(AppException):
    def __init__(self):
        super().__init__(
            message="Movie already exist",
            status_code=400
        )