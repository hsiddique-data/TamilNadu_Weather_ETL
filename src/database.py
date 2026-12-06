import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="siddique@1234",
    database="WeatherDB"
)

print("✅ Connected to MySQL successfully!")