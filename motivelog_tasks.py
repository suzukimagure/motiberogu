from motivelog_db import get_connection


def init_tasks_table():
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                subject TEXT,
                description TEXT,
                deadline TEXT,
                priority TEXT,
                completed INTEGER DEFAULT 0
            )
        ''')


def add_task(subject, description, deadline, priority):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO tasks (subject, description, deadline, priority) VALUES (?, ?, ?, ?)",
            (subject, description, deadline, priority),
        )


def update_task(task_id, subject, description, deadline, priority):
    with get_connection() as conn:
        conn.execute('''
            UPDATE tasks
            SET subject = ?, description = ?, deadline = ?, priority = ?
            WHERE id = ?
        ''', (subject, description, deadline, priority, task_id))


def mark_task_completed(task_id):
    with get_connection() as conn:
        conn.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))


def delete_task(task_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))


def delete_all_completed_tasks():
    with get_connection() as conn:
        conn.execute("DELETE FROM tasks WHERE completed = 1")


def get_all_incomplete_tasks_detailed():
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, subject, description, deadline, priority FROM tasks WHERE completed = 0"
        ).fetchall()


def get_completed_tasks():
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, subject, description, deadline, priority FROM tasks WHERE completed = 1"
        ).fetchall()


def search_tasks_by_keyword(keyword):
    like_query = f"%{keyword}%"
    with get_connection() as conn:
        return conn.execute('''
            SELECT id, subject, description, deadline, priority
            FROM tasks
            WHERE completed = 0 AND (subject LIKE ? OR description LIKE ?)
        ''', (like_query, like_query)).fetchall()
