import pandas as pd

df = pd.read_csv("data/GlobalWeatherRepository.csv")

print(df["wind_direction"].value_counts())
print(df["sunrise"].head(5).tolist())
print(df[["country", "location_name", "last_updated"]].head(3))
print(df[["wind_mph", "wind_kph", "wind_degree", "gust_mph", "gust_kph"]].isna().sum())