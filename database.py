import sqlite3

def init_db():
    conn = sqlite3.connect("weather.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            zip_code TEXT,
            city TEXT,
            temp REAL,
            humidity REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()