from sqlalchemy import func, insert, select
from sqlalchemy.orm import Session

from app.models import Weather


class WeatherRepository:
    def __init__(self, session: Session):
        self.session = session

    def count(self) -> int:
        return self.session.scalar(select(func.count()).select_from(Weather))

    def add_many(self, rows: list[dict]) -> None:
        self.session.execute(insert(Weather), rows)