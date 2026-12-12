import pandas as pd

df = pd.read_csv("data/GlobalWeatherRepository.csv")  # читає таблицю
print(df.shape)             # кількість рядків і колонок
print(df.dtypes)            # назви колонок і типи даних
print(df.head(3).T)         # перші 3 рядки