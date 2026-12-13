from datetime import date, datetime, timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.models import Weather, Wind

# колонки, які живуть у таблиці wind
WIND_FIELDS = (
    "wind_mph", "wind_kph", "wind_degree", "wind_direction",
    "gust_mph", "gust_kph", "should_go_outside",
)


class WeatherRepository:
    def __init__(self, session: Session):
        self.session = session

    def count(self) -> int:
        return self.session.scalar(select(func.count()).select_from(Weather))

    def add_many(self, rows: list[dict]) -> None:
        # кожен рядок CSV ділимо на дві частини: загальна погода і вітер
        objects = []
        for row in rows:
            wind = Wind(**{field: row[field] for field in WIND_FIELDS})
            weather_data = {k: v for k, v in row.items() if k not in WIND_FIELDS}
            # передаючи wind=..., ми пов'язуємо обидва об'єкти:
            # SQLAlchemy сам запише weather, візьме його id і підставить у wind.weather_id
            objects.append(Weather(**weather_data, wind=wind))
        self.session.add_all(objects)
        self.session.flush()  # відправляємо запис у базу (без фіксації)

    def find(self, country: str, day: date, location: str | None = None) -> list[Weather]:
        # межі доби: від 00:00 цього дня до 00:00 наступного
        start = datetime.combine(day, datetime.min.time())
        end = start + timedelta(days=1)

        query = (
            select(Weather)
            .options(joinedload(Weather.wind))  # одразу підтягуємо вітер з таблиці wind
            .where(func.lower(Weather.country) == country.lower())
            .where(Weather.last_updated >= start, Weather.last_updated < end)
            .order_by(Weather.location_name, Weather.last_updated)
        )
        if location:
            query = query.where(func.lower(Weather.location_name) == location.lower())
        return list(self.session.scalars(query).all())