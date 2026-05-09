from src.models.entities.movie_entity import MovieEntity
from src.models.dtos.movie.domain.v1.movie_response_dto import MovieResponseDTO

class MovieMapper:

    @staticmethod
    def to_dto(movie: MovieEntity) -> MovieResponseDTO:
        return MovieResponseDTO.model_validate(movie, from_attributes=True)

    @staticmethod
    def to_dto_list(movies: list[MovieEntity]) -> list[MovieResponseDTO]:
        return [MovieMapper.to_dto(m) for m in movies]