def transform_weather(city, weather_data):

    current = weather_data["current"]

    transformed_data = {
        "city": city,
        "latitude": weather_data["latitude"],
        "longitude": weather_data["longitude"],
        "observation_time": current["time"],
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "rainfall": current["rain"],
        "wind_speed": current["wind_speed_10m"],
        "wind_direction": current["wind_direction_10m"],
        "pressure": current["surface_pressure"],
        "weather_code": current["weather_code"],
        "is_day": current["is_day"],
        "data_source": "Open-Meteo"
    }

    return transformed_data