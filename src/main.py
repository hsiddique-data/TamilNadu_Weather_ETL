from load import insert_weather
from cities import cities
from api import get_weather
from transform import transform_weather

for city in cities:
    print("=" * 50)
    print(f"City: {city['city']}")

    weather = get_weather(
        city["latitude"],
        city["longitude"]
    )

    clean_data = transform_weather(
        city["city"],
        weather
    )

    insert_weather(clean_data)