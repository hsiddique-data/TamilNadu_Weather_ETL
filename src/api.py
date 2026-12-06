import requests


def get_weather(latitude, longitude):
    """
    Fetch current weather data from Open-Meteo API.
    """

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current=temperature_2m,"
        "relative_humidity_2m,"
        "rain,"
        "surface_pressure,"
        "wind_speed_10m,"
        "wind_direction_10m,"
        "weather_code,"
        "is_day"
    )

    response = requests.get(url)

    return response.json()