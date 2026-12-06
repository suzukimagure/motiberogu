import sqlite3
from contextlib import contextmanager

DB_NAME = "motivelog.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()
