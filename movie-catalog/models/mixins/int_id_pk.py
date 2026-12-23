from sqlalchemy import Integer, Identity
from sqlalchemy.orm import Mapped, mapped_column


class IdIntPk:
    id: Mapped[int] = mapped_column(
        Integer,
        Identity(always=True),
        primary_key=True,
    )
