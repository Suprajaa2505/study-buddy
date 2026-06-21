import sqlite3

def get_db():
    conn = sqlite3.connect("studybuddy.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            content TEXT NOT NULL
        )
    """)
    db.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    db.commit()

def save_chunks(session_id, chunks):
    db = get_db()
    db.execute("DELETE FROM chunks WHERE session_id = ?", (session_id,))
    for index, chunk in enumerate(chunks):
        db.execute(
            "INSERT INTO chunks (session_id, chunk_index, content) VALUES (?, ?, ?)",
            (session_id, index, chunk)
        )
    db.commit()

def get_chunks(session_id):
    db = get_db()
    rows = db.execute(
        "SELECT * FROM chunks WHERE session_id = ? ORDER BY chunk_index",
        (session_id,)
    ).fetchall()
    return [dict(row) for row in rows]

def save_message(session_id, role, content):
    db = get_db()
    db.execute(
        "INSERT INTO messages (session_id, role, content) VALUES (?, ?, ?)",
        (session_id, role, content)
    )
    db.commit()

def get_recent_messages(session_id, limit=5):
    db = get_db()
    rows = db.execute(
        "SELECT * FROM messages WHERE session_id = ? ORDER BY id DESC LIMIT ?",
        (session_id, limit)
    ).fetchall()
    messages = [dict(row) for row in rows]
    messages.reverse()
    return messages