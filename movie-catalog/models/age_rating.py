from typing import TYPE_CHECKING

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base
from models.mixins.int_id_pk import IdIntPk

if TYPE_CHECKING:
    from models import Movie


class AgeRating(IdIntPk, Base):
    name: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        index=True,
    )
    description: Mapped[str] = mapped_column(
        Text(),
        default="",
        server_default="",
    )
    movies: Mapped[list["Movie"]] = relationship(
        back_populates="age_rating_obj",
    )

    def __str__(self) -> str:
        return self.name
