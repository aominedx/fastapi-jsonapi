from fastapi import FastAPI
from fastapi_jsonapi import ApplicationBuilder

from api.generic_view import GenericView
from models import Movie, AgeRating, Genre
from schemas import (
    MovieCreateSchema,
    MovieUpdateSchema,
    MovieSchema,
    AgeRatingSchema,
    AgeRatingCreateSchema,
    AgeRatingUpdateSchema,
    GenreSchema,
    GenreCreateSchema,
    GenreUpdateSchema,
)


def build_jsonapi_app(app: FastAPI) -> ApplicationBuilder:
    builder = ApplicationBuilder(
        app=app,
        tags=["API"],
        prefix="/api",
    )
    builder.add_resource(
        path="/movies",
        tags=["Movies"],
        resource_type="movie",
        view=GenericView,
        model=Movie,
        schema=MovieSchema,
        schema_in_post=MovieCreateSchema,
        schema_in_patch=MovieUpdateSchema,
        model_id_field_name="id",
    )
    builder.add_resource(
        path="/age-ratings",
        tags=["Age Ratings"],
        resource_type="age-rating",
        view=GenericView,
        model=AgeRating,
        schema=AgeRatingSchema,
        schema_in_post=AgeRatingCreateSchema,
        schema_in_patch=AgeRatingUpdateSchema,
        model_id_field_name="name",
    )
    builder.add_resource(
        path="/genres",
        tags=["genre"],
        resource_type="genre",
        view=GenericView,
        model=Genre,
        schema=GenreSchema,
        schema_in_post=GenreCreateSchema,
        schema_in_patch=GenreUpdateSchema,
        model_id_field_name="name",
    )
    return builder
