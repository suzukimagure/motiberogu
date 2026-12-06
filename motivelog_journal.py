from datetime import date

from motivelog_db import get_connection


def init_journal_table():
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS journals (
                id INTEGER PRIMARY KEY,
                entry_date TEXT,
                title TEXT,
                content TEXT
            )
        ''')


def add_journal_entry(title, content):
    today = date.today().isoformat()
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO journals (entry_date, title, content) VALUES (?, ?, ?)",
            (today, title, content),
        )


def get_journal_entries():
    with get_connection() as conn:
        return conn.execute(
            "SELECT entry_date, title, content FROM journals ORDER BY entry_date DESC"
        ).fetchall()


def get_journal_by_date(entry_date):
    with get_connection() as conn:
        return conn.execute(
            "SELECT title, content FROM journals WHERE entry_date = ?", (entry_date,)
        ).fetchone()
