from motivelog_db import get_connection


def init_motivation_table():
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS motivation_points (
                id INTEGER PRIMARY KEY,
                total_points INTEGER DEFAULT 0
            )
        ''')
        conn.execute(
            "INSERT OR IGNORE INTO motivation_points (id, total_points) VALUES (1, 0)"
        )


def add_motivation_point(amount=1):
    with get_connection() as conn:
        conn.execute(
            "UPDATE motivation_points SET total_points = total_points + ? WHERE id = 1",
            (amount,),
        )


def get_total_points():
    with get_connection() as conn:
        row = conn.execute(
            "SELECT total_points FROM motivation_points WHERE id = 1"
        ).fetchone()
    return row[0] if row else 0
