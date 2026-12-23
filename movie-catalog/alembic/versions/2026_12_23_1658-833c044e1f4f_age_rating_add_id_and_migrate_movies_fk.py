"""age_rating add id and migrate movies fk

Revision ID: 833c044e1f4f
Revises: 5b5b3ea8d367
Create Date: 2026-12-23 16:58:18.486777

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "833c044e1f4f"
down_revision: Union[str, Sequence[str], None] = "5b5b3ea8d367"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("age_ratings", sa.Column("id", sa.Integer(), nullable=True))
    op.execute("CREATE SEQUENCE IF NOT EXISTS age_ratings_id_seq")
    op.execute(
        "ALTER TABLE age_ratings ALTER COLUMN id SET DEFAULT nextval('age_ratings_id_seq')"
    )
    op.execute(
        "UPDATE age_ratings SET id = nextval('age_ratings_id_seq') WHERE id IS NULL"
    )
    op.execute("ALTER SEQUENCE age_ratings_id_seq OWNED BY age_ratings.id")
    op.alter_column("age_ratings", "id", nullable=False)

    op.add_column("movies", sa.Column("age_rating_id", sa.Integer(), nullable=True))

    op.execute("""
        UPDATE movies m
        SET age_rating_id = ar.id
        FROM age_ratings ar
        WHERE m.age_rating = ar.name
    """)

    op.drop_constraint("fk_movies_age_rating_age_ratings", "movies", type_="foreignkey")
    op.drop_column("movies", "age_rating")

    op.drop_constraint("pk_age_ratings", "age_ratings", type_="primary")
    op.create_primary_key("pk_age_ratings", "age_ratings", ["id"])

    op.create_unique_constraint("uq_age_ratings_name", "age_ratings", ["name"])

    op.create_foreign_key(
        "fk_movies_age_rating_id_age_ratings",
        "movies",
        "age_ratings",
        ["age_rating_id"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade():
    op.add_column(
        "movies", sa.Column("age_rating", sa.String(length=20), nullable=True)
    )
    op.execute("""
        UPDATE movies m
        SET age_rating = ar.name
        FROM age_ratings ar
        WHERE m.age_rating_id = ar.id
    """)
    op.create_foreign_key(
        "fk_movies_age_rating_age_ratings",
        "movies",
        "age_ratings",
        ["age_rating"],
        ["name"],
        ondelete="SET NULL",
    )
    op.drop_constraint(
        "fk_movies_age_rating_id_age_ratings", "movies", type_="foreignkey"
    )
    op.drop_column("movies", "age_rating_id")
    op.drop_constraint("uq_age_ratings_name", "age_ratings", type_="unique")
    op.drop_constraint("pk_age_ratings", "age_ratings", type_="primary")
    op.alter_column("age_ratings", "id", nullable=True)
    op.drop_column("age_ratings", "id")
    op.create_primary_key("pk_age_ratings", "age_ratings", ["name"])
