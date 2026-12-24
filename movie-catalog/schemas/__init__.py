__all__ = (
    "MovieBaseSchema",
    "MovieSchema",
    "MovieCreateSchema",
    "MovieUpdateSchema",
    "AgeRatingBaseSchema",
    "AgeRatingCreateSchema",
    "AgeRatingUpdateSchema",
    "AgeRatingSchema",
    "GenreBaseSchema",
    "GenreCreateSchema",
    "GenreUpdateSchema",
    "GenreSchema",
)

from .movie import MovieBaseSchema, MovieSchema, MovieCreateSchema, MovieUpdateSchema
from .age_rating import (
    AgeRatingBaseSchema,
    AgeRatingCreateSchema,
    AgeRatingUpdateSchema,
    AgeRatingSchema,
)
from .genre import (
    GenreSchema,
    GenreBaseSchema,
    GenreCreateSchema,
    GenreUpdateSchema,
)
