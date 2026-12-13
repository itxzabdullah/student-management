import sqlite3
import os

def get_db():
    db_path = os.getenv("DB_PATH", "students.db")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll_no TEXT NOT NULL UNIQUE,
        department TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()