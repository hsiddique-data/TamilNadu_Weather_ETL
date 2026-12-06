import mysql.connector


def insert_weather(data):

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="siddique@1234",
        database="WeatherDB"
    )

    cursor = connection.cursor()

    sql = """
    INSERT INTO weather_data
    (
        city,
        latitude,
        longitude,
        observation_time,
        temperature,
        humidity,
        rainfall,
        wind_speed,
        wind_direction,
        pressure,
        weather_code,
        is_day,
        data_source
    )

    VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        data["city"],
        data["latitude"],
        data["longitude"],
        data["observation_time"],
        data["temperature"],
        data["humidity"],
        data["rainfall"],
        data["wind_speed"],
        data["wind_direction"],
        data["pressure"],
        data["weather_code"],
        data["is_day"],
        data["data_source"]
    )

    cursor.execute(sql, values)

    connection.commit()

    print(f"✅ {data['city']} inserted successfully!")

    cursor.close()
    connection.close()