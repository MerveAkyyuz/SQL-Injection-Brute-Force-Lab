import sqlite3
from logger import log_event


def create_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # admin var mı kontrol et
    cursor.execute("SELECT * FROM users WHERE username = ?", ("admin",))
    user = cursor.fetchone()

    if not user:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("admin", "1234")
        )
        log_event("Default admin user created", "INFO")

    conn.commit()
    conn.close()


def check_user(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    try:
        # ⚠️ BİLEREK VULNERABLE (SQL Injection demo için)
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        cursor.execute(query)

        result = cursor.fetchone()

        if result:
            log_event(f"[DB] Auth success: {username}", "INFO")
        else:
            log_event(f"[DB] Auth failed: {username}", "WARNING")

    except Exception as e:
        print("[ERROR] Database error:", e)
        log_event(f"[DB ERROR] {str(e)}", "ALERT")
        result = None

    conn.close()
    return result