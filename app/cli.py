from datetime import datetime

from app.database import SessionLocal
from app.models import Weather
from app.services import find_weather


def ask_date():
    """Питає дату, поки користувач не введе її у форматі РРРР-ММ-ДД."""
    while True:
        text = input("Дата (РРРР-ММ-ДД, наприклад 2024-05-16): ").strip()
        try:
            return datetime.strptime(text, "%Y-%m-%d").date()
        except ValueError:
            print("Невірний формат дати, спробуйте ще раз.")


def print_weather(item: Weather) -> None:
    wind = item.wind
    print("-" * 40)
    print(f"Країна:            {item.country}")
    print(f"Місцевість:        {item.location_name}")
    print(f"Оновлено:          {item.last_updated:%Y-%m-%d %H:%M}")
    print(f"Схід сонця:        {item.sunrise.strftime('%H:%M') if item.sunrise else 'немає даних'}")
    print(f"Вітер:             {wind.wind_kph} км/год ({wind.wind_mph} миль/год)")
    print(f"Напрямок вітру:    {wind.wind_direction.value} ({wind.wind_degree}°)")
    print(f"Пориви:            {wind.gust_kph} км/год ({wind.gust_mph} миль/год)")
    print(f"Чи варто виходити: {'так' if wind.should_go_outside else 'ні'}")


def main() -> None:
    country = input("Країна (англійською, наприклад Ukraine): ").strip()
    day = ask_date()
    location = input("Місто (необов'язково, Enter щоб пропустити): ").strip() or None

    with SessionLocal() as session:
        results = find_weather(session, country, day, location)
        if not results:
            print("За цими даними погоди не знайдено.")
            return
        print(f"Знайдено записів: {len(results)}")
        for item in results:
            print_weather(item)


if __name__ == "__main__":
    main()