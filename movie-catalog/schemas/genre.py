from typing import Annotated, Optional, TYPE_CHECKING

from fastapi_jsonapi.types_metadata import RelationshipInfo
from fastapi_jsonapi.schema_base import BaseModel
from pydantic import StringConstraints

if TYPE_CHECKING:
    from schemas import MovieSchema


class GenreBaseSchema(BaseModel):
    name: Annotated[
        str,
        StringConstraints(
            min_length=1,
            max_length=20,
            to_lower=True,
        ),
    ]
    description: str
    movies: Annotated[
        Optional[list["MovieSchema"]],
        RelationshipInfo(
            resource_type="movie",
            many=True,
        ),
    ] = None


class GenreCreateSchema(GenreBaseSchema):
    """
    Create
    """


class GenreUpdateSchema(GenreBaseSchema):
    description: str | None = None


class GenreSchema(GenreBaseSchema):
    name: str
