
import sqlite3

DB_NAME = "agent.db"


def initialize_database():

    with sqlite3.connect(DB_NAME) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_name TEXT NOT NULL,
                status TEXT DEFAULT 'Pending'
            )
        """)


def save_task(task_name):

    task_name = task_name.strip()

    if not task_name or len(task_name) > 200:
        raise ValueError("Task must contain 1–200 characters.")

    with sqlite3.connect(DB_NAME) as conn:

        cursor = conn.execute(
            "INSERT INTO tasks (task_name, status) VALUES (?, ?)",
            (task_name, "Pending")
        )

        task_id = cursor.lastrowid

    return {
        "message": "Task saved successfully",
        "task_id": task_id,
        "task_name": task_name
    }


def get_tasks():

    with sqlite3.connect(DB_NAME) as conn:

        cursor = conn.execute(
            "SELECT id, task_name, status FROM tasks ORDER BY id DESC"
        )

        rows = cursor.fetchall()

    return [
        {
            "id": row[0],
            "task": row[1],
            "status": row[2]
        }
        for row in rows
    ]


def complete_task(task_id):

    with sqlite3.connect(DB_NAME) as conn:

        cursor = conn.execute(
            "UPDATE tasks SET status = 'Completed' WHERE id = ?",
            (task_id,)
        )

        if cursor.rowcount == 0:
            raise ValueError("Task ID not found.")

    return {
        "message": "Task marked as completed",
        "task_id": task_id
    }
