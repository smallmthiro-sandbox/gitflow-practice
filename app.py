"""Small web API to look up users (practice for Code scanning)."""

import sqlite3

from flask import Flask, request

app = Flask(__name__)
DB_PATH = "users.db"


@app.route("/users")
def find_user():
    """Return the user whose name matches the "name" query parameter."""
    name = request.args.get("name", "")
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        # Practice only: vulnerable on purpose. The input goes straight into the SQL.
        query = f"SELECT id, name, email FROM users WHERE name = '{name}'"
        cursor.execute(query)
        row = cursor.fetchone()
    finally:
        conn.close()
    if row is None:
        return {"error": "not found"}, 404
    return {"id": row[0], "name": row[1], "email": row[2]}
