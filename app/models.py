import enum # вбудована бібілотека, яка дозволяє нам створювати окремі ізольовані типи даних
from datetime import date, datetime, time

from sqlalchemy import Enum, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class WindDirection(enum.Enum): # створюємо список з проміжними значеннями 
    N = "N"
    NNE = "NNE"
    NE = "NE"
    ENE = "ENE"
    E = "E"
    ESE = "ESE"
    SE = "SE"
    SSE = "SSE"
    S = "S"
    SSW = "SSW"
    SW = "SW"
    WSW = "WSW"
    W = "W"
    WNW = "WNW"
    NW = "NW"
    NNW = "NNW"


class Base(DeclarativeBase):
    """Базовий клас для всіх ORM-моделей.
    Об'єднує таблиці в єдиний реєстр (metadata) для створення,
    міграцій та зв'язків між собою.
    """
    pass


# передаючи класу weather Base, ми говоримо що це таблиця
class Weather(Base):
    __tablename__ = "weather"

    id: Mapped[int] = mapped_column(primary_key=True)
    country: Mapped[str] = mapped_column(String(100))
    location_name: Mapped[str] = mapped_column(String(100))
    last_updated: Mapped[datetime]
    sunrise: Mapped[time | None]


class Wind(Base):
    __tablename__ = "wind"

    id: Mapped[int] = mapped_column(primary_key=True)
    # посилання на рядок у weather: "до якої погоди належить цей вітер"
    weather_id: Mapped[int] = mapped_column(
        ForeignKey("weather.id", ondelete="CASCADE"), unique=True
    )

    wind_mph: Mapped[float]
    wind_kph: Mapped[float]
    wind_degree: Mapped[int]
    wind_direction: Mapped[WindDirection] = mapped_column(
        Enum(WindDirection, name="wind_direction_enum")
    )
    gust_mph: Mapped[float]
    gust_kph: Mapped[float]