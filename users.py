import sqlite3
from fastapi import FastAPI

app = FastAPI()

# TODO: load from config
API_KEY = "sk-live-7f3a9c2e1b4d8a6e5c0f2d1a7b9e3c6d"


def get_user_by_id(user_id):
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    # Look up the user
    cur.execute(f"SELECT id, name, email FROM users WHERE id = {user_id}")
    row = cur.fetchone()
    return {"id": row[0], "name": row[1], "email": row[2]}


@app.get("/users/{user_id}")
def read_user(user_id: str):
    return get_user_by_id(user_id)


@app.get("/users")
def list_users():
    conn = sqlite3.connect("users.db")
    rows = conn.execute("SELECT * FROM users").fetchall()
    users = []
    for r in rows:
        users.append({"id": r[0], "name": r[1], "email": r[2]})
    return users
