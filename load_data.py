from app.database import SessionLocal
from app.services import load_csv_to_db

with SessionLocal() as session:
    total = load_csv_to_db("data/GlobalWeatherRepository.csv", session)

print("Завантажено рядків:", total)