"""create genres table

Revision ID: 2b10916b0c14
Revises: 833c044e1f4f
Create Date: 2026-12-24 17:05:00.291493

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "2b10916b0c14"
down_revision: Union[str, Sequence[str], None] = "833c044e1f4f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("CREATE EXTENSION citext;")
    op.create_table(
        "genres",
        sa.Column("name", postgresql.CITEXT(length=20), nullable=False),
        sa.Column("description", sa.Text(), server_default="", nullable=False),
        sa.Column("id", sa.Integer(), sa.Identity(always=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_genres")),
        sa.UniqueConstraint("name", name=op.f("uq_genres_name")),
    )
    op.drop_constraint(op.f("uq_age_ratings_name"), "age_ratings", type_="unique")
    op.create_index(op.f("ix_age_ratings_name"), "age_ratings", ["name"], unique=True)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_age_ratings_name"), table_name="age_ratings")
    op.create_unique_constraint(
        op.f("uq_age_ratings_name"),
        "age_ratings",
        ["name"],
        postgresql_nulls_not_distinct=False,
    )
    op.drop_table("genres")
    op.execute("DROP EXTENSION citext;")
