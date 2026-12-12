import os

# Ми надаємо посилання на нашу базу (для 5 завдання потрібно буде змінити лише її)
DATABASE_URL = os.getenv(
    "DATABASE_URL",

    # адрес + інструмент / логін і пароль / хост і порт / назва бази
    "postgresql+psycopg2://postgres:05092006@localhost:5432/weather_db",
)

if DATABASE_URL:
    print("Connect")
else:
    print('NoConnect')