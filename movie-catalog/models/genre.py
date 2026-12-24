from typing import TYPE_CHECKING

from sqlalchemy import Text
from sqlalchemy.dialects.postgresql import CITEXT
from sqlalchemy.orm import mapped_column, Mapped, relationship

if TYPE_CHECKING:
    from models import Movie
from models.base import Base
from models.mixins.int_id_pk import IdIntPk
from models.movie_genre import MovieGenre


class Genre(IdIntPk, Base):
    name: Mapped[str] = mapped_column(
        CITEXT(20),
        unique=True,
    )
    description: Mapped[str] = mapped_column(
        Text,
        default="",
        server_default="",
    )

    movies: Mapped[list["Movie"]] = relationship(
        back_populates="genres",
        secondary=MovieGenre.__table__,
    )

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"Movie(id={self.id}, title={self.name!r})"
