import pandas as pd
import matplotlib.pyplot as plt

from cities import cities
from api import get_weather
from transform import transform_weather

weather_list = []

for city in cities:

    weather = get_weather(
        city["latitude"],
        city["longitude"]
    )

    clean_data = transform_weather(
        city["city"],
        weather
    )

    weather_list.append(clean_data)

df = pd.DataFrame(weather_list)

print(df)

print("\n===== Dataset Information =====")
df.info()

print("\n===== Missing Values =====")
print(df.isnull().sum())

print("\n===== Duplicate Rows =====")
print(df.duplicated().sum())

print("\n===== Summary Statistics =====")
print(df.describe())

# Temperature by City

plt.figure(figsize=(14, 7))

plt.bar(
    df["city"],
    df["temperature"]
)

plt.title("Temperature by City", fontsize=16)

plt.xlabel("City", fontsize=12)

plt.ylabel("Temperature (°C)", fontsize=12)

plt.xticks(rotation=45, ha="right")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.show()

plt.figure(figsize=(14, 7))

plt.bar(
    df["city"],
    df["rainfall"]
)

plt.title("Rainfall by City", fontsize=16)

plt.xlabel("City", fontsize=12)

plt.ylabel("Rainfall (mm)", fontsize=12)

plt.xticks(rotation=45, ha="right")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.show()

# Wind Speed by City

plt.figure(figsize=(14, 7))

plt.bar(
    df["city"],
    df["wind_speed"]
)

plt.title("Wind Speed by City", fontsize=16)

plt.xlabel("City", fontsize=12)

plt.ylabel("Wind Speed (km/h)", fontsize=12)

plt.xticks(rotation=45, ha="right")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.show()

# Humidity by City

plt.figure(figsize=(14, 7))

plt.bar(
    df["city"],
    df["humidity"]
)

plt.title("Humidity by City", fontsize=16)

plt.xlabel("City", fontsize=12)

plt.ylabel("Humidity (%)", fontsize=12)

plt.xticks(rotation=45, ha="right")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.show()