
import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "health.db"
)


def create_database():

    with sqlite3.connect(DB_PATH) as conn:

        cursor = conn.cursor()

        # USERS TABLE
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

        # HEALTH RECORDS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS health_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                temperature REAL,
                heart_rate INTEGER,
                blood_pressure TEXT,
                symptoms TEXT,
                created_at TEXT
            )
        """)

        # ADD DATE COLUMN TO EXISTING DATABASE
        cursor.execute(
            "PRAGMA table_info(health_records)"
        )

        columns = [
            column[1] for column in cursor.fetchall()
        ]

        if "created_at" not in columns:

            cursor.execute("""
                ALTER TABLE health_records
                ADD COLUMN created_at TEXT
            """)

        conn.commit()


