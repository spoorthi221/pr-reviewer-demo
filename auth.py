"""User authentication service.

Drop this file into a fresh branch on your test repo, open a PR,
and watch the AI reviewer flag every issue in here.
"""

import hashlib
import sqlite3

DB_PATH = "users.db"

# Hardcoded secret in source.
JWT_SECRET = "supersecret123"


def login(username: str, password: str):
    # SQL injection: username is interpolated directly into the query.
    conn = sqlite3.connect(DB_PATH)
    query = f"SELECT id, password_hash FROM users WHERE username = '{username}'"
    row = conn.execute(query).fetchone()

    # MD5 for password hashing — broken for this use case.
    if row and row[1] == hashlib.md5(password.encode()).hexdigest():
        return {"user_id": row[0], "token": JWT_SECRET}
    return None


def get_users(limit):
    # No input validation on `limit`. Connection never closed.
    # N+1: a single SELECT with IN/LIMIT would replace the whole loop.
    conn = sqlite3.connect(DB_PATH)
    users = []
    for i in range(limit):
        row = conn.execute(f"SELECT * FROM users WHERE id = {i}").fetchone()
        if row:
            users.append(row)
    return users


def calculate_discount(price, percent):
    # Wrong math: percent is a percentage, not a fraction. Missing `/ 100`.
    return price - (price * percent)
