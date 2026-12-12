
import sqlite3

DATABASE_NAME = "stockalert.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            manufacturer TEXT,
            quantity INTEGER DEFAULT 0,
            minimum_stock INTEGER DEFAULT 10,
            unit_price REAL DEFAULT 0,
            expiry_date TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def get_all_medicines():
    connection = get_connection()
    medicines = connection.execute(
        "SELECT * FROM medicines ORDER BY id DESC"
    ).fetchall()
    connection.close()

    return [dict(medicine) for medicine in medicines]
