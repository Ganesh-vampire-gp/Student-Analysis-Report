# db_connection.py
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "results.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    with open(Path(__file__).resolve().parent.parent / "sql" / "create_tables.sql", "r") as f:
        cur.executescript(f.read())
    with open(Path(__file__).resolve().parent.parent / "sql" / "insert_sample_data.sql", "r") as f:
        cur.executescript(f.read())
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized at:", DB_PATH)
