import sqlite3
from contextlib import closing


def find_user(db_path, username):
    """Find a user by name and return (id, name, email)."""
    with closing(sqlite3.connect(db_path)) as conn:
        cursor = conn.cursor()
        query = "SELECT id, name, email FROM users WHERE name = ?"
        cursor.execute(query, (username,))
        return cursor.fetchone()
