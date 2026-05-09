from sqlalchemy.ext.asyncio import AsyncSession

from src.repositories.auth.adapters.user_postgres_adapter import UserPostgresAdapter
from src.repositories.movie.adapters.movie_postgres_adapter import MoviePostgresAdapter

from src.logics.auth.auth_logic import AuthLogic
from src.logics.movie.movie_logic import MovieLogic


class Container:

    # ---------------- AUTH ----------------

    def get_user_repository(
        self,
        session: AsyncSession
    ):
        return UserPostgresAdapter(session=session)

    def get_auth_logic(
        self,
        session: AsyncSession
    ):
        return AuthLogic(
            user_repository=self.get_user_repository(session)
        )

    # ---------------- MOVIES ----------------

    def get_movie_repository(
        self,
        session: AsyncSession
    ):
        return MoviePostgresAdapter(session=session)

    def get_movie_logic(
        self,
        session: AsyncSession
    ):
        return MovieLogic(
            movie_repository=self.get_movie_repository(session)
        )


container = Container()