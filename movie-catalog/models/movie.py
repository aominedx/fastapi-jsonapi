from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from models.base import Base
from models.mixins.int_id_pk import IdIntPk

# from models.movie_genre import MovieGenre

if TYPE_CHECKING:
    from models import AgeRating, Genre

from models.movie_genre import MovieGenre


class Movie(IdIntPk, Base):
    title: Mapped[str] = mapped_column(
        String(120),
        index=True,
    )
    description: Mapped[str] = mapped_column(
        Text,
        default="",
        server_default="",
    )
    release_date: Mapped[date | None] = mapped_column(
        Date,
    )
    duration: Mapped[int | None] = mapped_column(
        Integer,
    )

    age_rating_id: Mapped[int | None] = mapped_column(
        ForeignKey("age_ratings.id", ondelete="SET NULL"),
    )
    age_rating_obj: Mapped["AgeRating | None"] = relationship(
        back_populates="movies",
    )
    genres: Mapped[list["Genre"]] = relationship(
        back_populates="movies",
        secondary=MovieGenre.__table__,
    )

    def __str__(self) -> str:
        return self.title

    def __repr__(self) -> str:
        return f"Movie(id={self.id}, title={self.title!r})"
