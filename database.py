import sqlite3
from config import DATABASE_PATH


def connect():
    return sqlite3.connect(DATABASE_PATH)


def setup_database():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            facebook_id TEXT UNIQUE,
            name TEXT,
            is_admin INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    setup_database()
    print("تم إنشاء قاعدة البيانات بنجاح.")
