from datetime import date
from typing import Annotated, Optional, TYPE_CHECKING

from annotated_types import MinLen, MaxLen
from fastapi_jsonapi.types_metadata import RelationshipInfo
from fastapi_jsonapi.schema_base import BaseModel

if TYPE_CHECKING:
    from schemas import AgeRatingSchema, GenreSchema

title_constrained = Annotated[
    str,
    MinLen(1),
    MaxLen(120),
]


class MovieBaseSchema(BaseModel):

    title: str
    description: str
    release_date: date | None = None
    duration: int | None = None
    age_rating_id: int | None = None
    age_rating_obj: Annotated[
        Optional["AgeRatingSchema"],
        RelationshipInfo(
            resource_type="age-rating",
            id_field_name="name",  # ← связь по name
            resource_id_example="PG-13",
        ),
    ] = None
    genres: Annotated[
        Optional[list["GenreSchema"]],
        RelationshipInfo(
            resource_type="genre",
            id_field_name="name",
            resource_id_example="history",
            many=True,
        ),
    ] = None


class MovieCreateSchema(MovieBaseSchema):
    """
    Create
    """

    title: title_constrained


class MovieUpdateSchema(MovieBaseSchema):
    title: title_constrained | None = None
    description: str | None = None
    release_date: date | None = None
    duration: int | None = None


class MovieSchema(MovieBaseSchema):
    id: int
