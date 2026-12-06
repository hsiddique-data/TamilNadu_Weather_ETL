def clean_weather(data):
    """
    Clean and validate weather data.
    """

    current = data["current"]

    # Missing value handling
    temperature = current.get("temperature_2m", 0)
    humidity = current.get("relative_humidity_2m", 0)
    rainfall = current.get("rain", 0)
    pressure = current.get("surface_pressure", 0)
    wind_speed = current.get("wind_speed_10m", 0)
    wind_direction = current.get("wind_direction_10m", 0)
    weather_code = current.get("weather_code", -1)
    is_day = current.get("is_day", 0)

    cleaned_data = {
        "temperature_2m": temperature,
        "relative_humidity_2m": humidity,
        "rain": rainfall,
        "surface_pressure": pressure,
        "wind_speed_10m": wind_speed,
        "wind_direction_10m": wind_direction,
        "weather_code": weather_code,
        "is_day": is_day,
        "time": current.get("time")
    }

    return cleaned_data