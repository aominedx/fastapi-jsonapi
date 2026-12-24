from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from models import Base
from models.mixins.int_id_pk import IdIntPk


class MovieGenre(IdIntPk, Base):
    __tablename__ = "movie_genre_association"

    movie_id: Mapped[int] = mapped_column(
        ForeignKey("movies.id", ondelete="CASCADE"),
    )
    genre_id: Mapped[int] = mapped_column(
        ForeignKey("genres.id", ondelete="CASCADE"),
    )

    __table_args__ = (UniqueConstraint("movie_id", "genre_id"),)
