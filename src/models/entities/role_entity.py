from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.common.database.base import Base
from .associations.role_permission import role_permissions


class RoleEntity(Base):

    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    users = relationship("UserEntity", back_populates="role")

    permissions = relationship(
        "PermissionEntity",
        secondary=role_permissions,
        back_populates="roles"
    )