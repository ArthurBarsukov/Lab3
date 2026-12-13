from datetime import date

import pandas as pd
from sqlalchemy.orm import Session

from app.models import Weather, WindDirection
from app.repository import WeatherRepository

# межі, за яких виходити на вулицю ще можна: 36 км/год = 10 м/с, 54 км/год = 15 м/с
MAX_WIND_KPH = 36
MAX_GUST_KPH = 54

COLUMNS = [
    "country", "location_name", "last_updated", "sunrise",
    "wind_mph", "wind_kph", "wind_degree", "wind_direction",
    "gust_mph", "gust_kph",
]


def read_csv(path: str) -> list[dict]:
    df = pd.read_csv(path, usecols=COLUMNS)

    df["last_updated"] = pd.to_datetime(df["last_updated"], format="%Y-%m-%d %H:%M")
    df["sunrise"] = pd.to_datetime(df["sunrise"], format="%I:%M %p", errors="coerce").dt.time
    df["wind_direction"] = df["wind_direction"].map(WindDirection)

    records = df.to_dict("records")
    for row in records:
        row["should_go_outside"] = can_go_outside(row["wind_kph"], row["gust_kph"])
        if pd.isna(row["sunrise"]):
            row["sunrise"] = None
    return records


def load_csv_to_db(path: str, session: Session, batch_size: int = 10000) -> int:
    repo = WeatherRepository(session)

    if repo.count() > 0:
        raise RuntimeError("Таблиця weather уже містить дані, повторне завантаження скасовано")

    records = read_csv(path)
    for start in range(0, len(records), batch_size):
        repo.add_many(records[start:start + batch_size])
    session.commit()
    return len(records)

def can_go_outside(wind_kph: float, gust_kph: float) -> bool:
    """Формула для колонки "Чи варто виходити на вулицю".
    True (так), якщо і вітер, і пориви не сильніші за встановлені межі."""
    return bool(wind_kph <= MAX_WIND_KPH and gust_kph <= MAX_GUST_KPH)

def find_weather(session: Session, country: str, day: date, location: str | None = None) -> list[Weather]:
    """Пошук погоди за країною, датою та (за бажанням) містом."""
    return WeatherRepository(session).find(country.strip(), day, location.strip() if location else None)