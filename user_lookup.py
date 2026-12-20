import sqlite3


def find_user(db_path, username):
    """Find a user by name and return (id, name, email)."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = f"SELECT id, name, email FROM users WHERE name = '{username}'"
    cursor.execute(query)
    result = cursor.fetchone()
    return result
