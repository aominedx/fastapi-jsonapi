from datetime import date

from pydantic import BaseModel


class MovieAttributesSchema(BaseModel):
    title: str
    description: str
    release_date: date | None = None
    duration: int | None = None
