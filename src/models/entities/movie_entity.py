from sqlalchemy import String, ForeignKey, Index, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from src.common.database.base import Base
from src.models.types.movie_status_type import MovieStatusType


class MovieEntity(Base):

    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        index=True,
        nullable=False
    )
    user = relationship(
        "UserEntity",
        back_populates="movies"
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)

    genre: Mapped[str] = mapped_column(String(100), index=True)

    status: Mapped[MovieStatusType] = mapped_column(nullable=False)
    
    rating: Mapped[float | None] = mapped_column(Float, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow,
        index=True
    )
    
    updated_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
        index=True
    )

    __table_args__ = (
        Index("idx_user_status", "user_id", "status"),
    )
