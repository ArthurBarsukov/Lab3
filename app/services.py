import pandas as pd
from sqlalchemy.orm import Session

from app.models import WindDirection
from app.repository import WeatherRepository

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