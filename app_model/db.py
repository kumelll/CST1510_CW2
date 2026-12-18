import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


def db_connect(dbfile=DB_PATH):
  """Connect to SQLite Database"""
  return sqlite3.connect(DB_PATH)

