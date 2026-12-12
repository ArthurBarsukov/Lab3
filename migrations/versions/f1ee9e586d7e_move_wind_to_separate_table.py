"""move wind to separate table

Revision ID: f1ee9e586d7e
Revises: 844d70ab1e28
Create Date: 2026-12-13 00:38:42.369572

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = 'f1ee9e586d7e'
down_revision: Union[str, Sequence[str], None] = '844d70ab1e28'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


WIND_VALUES = ('N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE',
               'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW')

# тип enum уже створений першою міграцією, тому в Postgres не створюємо його вдруге
direction_type = sa.Enum(*WIND_VALUES, name='wind_direction_enum').with_variant(
    postgresql.ENUM(*WIND_VALUES, name='wind_direction_enum', create_type=False),
    'postgresql',
)

WIND_COLUMNS = [
    ('wind_mph', sa.Double()),
    ('wind_kph', sa.Double()),
    ('wind_degree', sa.Integer()),
    ('wind_direction', direction_type),
    ('gust_mph', sa.Double()),
    ('gust_kph', sa.Double()),
]


def upgrade() -> None:
    """Upgrade schema."""
    # 1. створюємо нову таблицю
    op.create_table(
        'wind',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('weather_id', sa.Integer(), nullable=False),
        *[sa.Column(name, type_, nullable=False) for name, type_ in WIND_COLUMNS],
        sa.ForeignKeyConstraint(['weather_id'], ['weather.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('weather_id'),
    )

    # 2. копіюємо дані з weather у wind
    op.execute("""
        INSERT INTO wind (weather_id, wind_mph, wind_kph, wind_degree,
                          wind_direction, gust_mph, gust_kph)
        SELECT id, wind_mph, wind_kph, wind_degree,
               wind_direction, gust_mph, gust_kph
        FROM weather
    """)

    # 3. тільки тепер видаляємо старі колонки
    for name, _ in WIND_COLUMNS:
        op.drop_column('weather', name)


def downgrade() -> None:
    """Downgrade schema."""
    # 1. повертаємо колонки (поки що можуть бути порожніми)
    for name, type_ in WIND_COLUMNS:
        op.add_column('weather', sa.Column(name, type_, nullable=True))

    # 2. повертаємо дані з wind назад
    for name, _ in WIND_COLUMNS:
        op.execute(
            f"UPDATE weather SET {name} = "
            f"(SELECT w.{name} FROM wind w WHERE w.weather_id = weather.id)"
        )

    # 3. колонки знову обов'язкові, як було
    for name, type_ in WIND_COLUMNS:
        op.alter_column('weather', name, existing_type=type_, nullable=False)

    # 4. видаляємо таблицю wind
    op.drop_table('wind')