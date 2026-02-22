import sqlite3


def init_db(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_users(db_name, users):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    for user in users:
        cursor.execute("""
            INSERT OR REPLACE INTO users (id, name, email)
            VALUES (?, ?, ?)
        """, (user["id"], user["name"], user["email"]))

    conn.commit()
    conn.close()