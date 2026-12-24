"""create movie_genre_association table

Revision ID: 5c8f6b4e9583
Revises: 2b10916b0c14
Create Date: 2026-12-24 18:05:36.501917

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "5c8f6b4e9583"
down_revision: Union[str, Sequence[str], None] = "2b10916b0c14"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "movie_genre_association",
        sa.Column("id", sa.Integer(), sa.Identity(always=True), nullable=False),
        sa.Column("movie_id", sa.Integer(), nullable=False),
        sa.Column("genre_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["genre_id"],
            ["genres.id"],
            name=op.f("fk_movie_genre_association_genre_id_genres"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["movie_id"],
            ["movies.id"],
            name=op.f("fk_movie_genre_association_movie_id_movies"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_movie_genre_association")),
        sa.UniqueConstraint(
            "movie_id",
            "genre_id",
            name=op.f("uq_movie_genre_association_movie_id_genre_id"),
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("movie_genre_association")
