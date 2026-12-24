from fastapi_jsonapi.types_metadata import RelationshipInfo
from fastapi_jsonapi.schema_base import BaseModel
from typing import Annotated, Optional, TYPE_CHECKING

from annotated_types import MinLen, MaxLen

name_constrained = Annotated[
    str,
    MinLen(1),
    MaxLen(20),
]
if TYPE_CHECKING:
    from schemas import MovieSchema


class AgeRatingBaseSchema(BaseModel):
    name: str
    description: str
    movies: Annotated[
        Optional[list["MovieSchema"]],
        RelationshipInfo(
            resource_type="movie",
            many=True,
        ),
    ] = None


class AgeRatingCreateSchema(AgeRatingBaseSchema):
    name: name_constrained


class AgeRatingUpdateSchema(AgeRatingBaseSchema):
    name: name_constrained | None = None
    description: str | None = None


class AgeRatingSchema(AgeRatingBaseSchema):
    """
    Age Rating
    """
