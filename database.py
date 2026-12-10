
import sqlite3

def create_database():
    print("Database function started")

    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            gender TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS health_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            temperature REAL,
            heart_rate INTEGER,
            blood_pressure TEXT,
            symptoms TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully")

