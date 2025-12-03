import requests
import sqlite3
from datetime import datetime

API_KEY = "08ddbe7debd88551fd7b79664781682e"  # Replace with your OpenWeatherMap API key

def fetch_and_store_weather_by_zip(zip_code: str):
    url = f"https://api.openweathermap.org/data/2.5/weather?zip={zip_code},us&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    print(response.status_code, data)

    if response.status_code != 200:
        print(f"Error: {data}")
        return

    conn = sqlite3.connect("weather.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO weather (zip_code, city, temp, humidity, timestamp) VALUES (?, ?, ?, ?, ?)",
        (
            zip_code,
            data["name"],
            data["main"]["temp"],
            data["main"]["humidity"],
            datetime.utcnow().isoformat()
        )
    )
    conn.commit()
    conn.close()