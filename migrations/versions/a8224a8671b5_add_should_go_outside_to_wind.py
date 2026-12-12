"""add should_go_outside to wind

Revision ID: a8224a8671b5
Revises: f1ee9e586d7e
Create Date: 2026-12-13 00:56:52.392124

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a8224a8671b5'
down_revision: Union[str, Sequence[str], None] = 'f1ee9e586d7e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # 1. додаємо колонку; поки що вона може бути порожньою, бо в таблиці вже є рядки
    op.add_column('wind', sa.Column('should_go_outside', sa.Boolean(), nullable=True))

    # 2. заповнюємо її для всіх наявних рядків за тією самою формулою:
    # вітер <= 36 км/год і пориви <= 54 км/год
    op.execute("""
        UPDATE wind
        SET should_go_outside = CASE
            WHEN wind_kph <= 36 AND gust_kph <= 54 THEN TRUE
            ELSE FALSE
        END
    """)

    # 3. порожніх значень більше немає, тому робимо колонку обов'язковою
    op.alter_column('wind', 'should_go_outside', existing_type=sa.Boolean(), nullable=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('wind', 'should_go_outside')
