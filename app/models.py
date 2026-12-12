import enum # вбудована бібілотека, яка дозволяє нам створювати окремі ізольовані типи даних
from datetime import date, datetime, time

from sqlalchemy import Enum, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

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
    __tablename__ = "weather" # name a table 

    id: Mapped[int] = mapped_column(primary_key=True) # mapped - оголошує саму назву колонки з типом даних, mapped_column - це як доп налаштування
    country: Mapped[str] = mapped_column(String(100))
    location_name: Mapped[str] = mapped_column(String(100))
    last_updated: Mapped[datetime]
    sunrise: Mapped[time | None]

    wind_mph: Mapped[float]
    wind_kph: Mapped[float]
    wind_degree: Mapped[int]

    # тут відбувається теж саме, але ми задаємо вже створений наш тип даних
    # а в середині налаштування, обираємо те, як наша база буде сприймати і зберігати ці дані
    wind_direction: Mapped[WindDirection] = mapped_column( 
        Enum(WindDirection, name="wind_direction_enum")
    )
    gust_mph: Mapped[float]
    gust_kph: Mapped[float]
