from fastapi import FastAPI
from fastapi_jsonapi import ApplicationBuilder

from api.generic_view import GenericView
from models import Movie
from schemas import MovieCreateSchema, MovieUpdateSchema, MovieSchema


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
    )
    return builder
