import sqlite3

def create_user_tables(conn):
    curr = conn.cursor()
    curr.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
        """)
    conn.commit()
