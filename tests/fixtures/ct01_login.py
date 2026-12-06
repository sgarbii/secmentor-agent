"""Login module of a small internal app (test fixture for SecMentor CT01)."""
import sqlite3


def get_conn():
    conn = sqlite3.connect("app.db")
    conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT, role TEXT)")
    return conn


def login(username, password):
    conn = get_conn()
    sql = f"SELECT role FROM users WHERE username = '{username}' AND password = '{password}'"
    row = conn.execute(sql).fetchone()
    return row[0] if row else None


if __name__ == "__main__":
    user = input("Username: ")
    pw = input("Password: ")
    role = login(user, pw)
    print(f"Welcome! Role: {role}" if role else "Access denied")
