from fastapi import FastAPI
from fetch_weather import fetch_and_store_weather_by_zip
from database import init_db
import sqlite3
from fastapi.responses import HTMLResponse

app = FastAPI()
init_db()

@app.get("/weather/zip/{zip_code}", response_class=HTMLResponse)

def get_weather_by_zip(zip_code: str):
    fetch_and_store_weather_by_zip(zip_code)

    conn = sqlite3.connect("weather.db")
    c = conn.cursor()
    c.execute("SELECT city, temp, humidity, timestamp FROM weather WHERE zip_code = ? ORDER BY id DESC LIMIT 1", (zip_code,))
    row = c.fetchone()
    conn.close()

    if row:
        return f"""
        <html>
            <head>
                <title>Weather for {zip_code}</title>
                <style>
                    body {{
                        font-family: Arial, sans-serif;
                        margin: 40px;
                        background: #f4f4f4;
                        color: #333;
                    }}
                    .weather-box {{
                        background: white;
                        padding: 20px;
                        border-radius: 8px;
                        max-width: 400px;
                        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
                    }}
                    h2 {{
                        margin-top: 0;
                    }}
                    p {{
                        line-height: 1.5;
                        margin: 8px 0;
                    }}
                </style>
            </head>
            <body>
                <div class="weather-box">
                    <h2>Weather for ZIP {zip_code}</h2>
                    <p><strong>City:</strong> {row[0]}</p>
                    <p><strong>Temperature (°C):</strong> {row[1]}</p>
                    <p><strong>Humidity (%):</strong> {row[2]}</p>
                    <p><strong>Timestamp:</strong> {row[3]}</p>
                </div>
            </body>
        </html>
        """
    return "<p>No data available</p>"