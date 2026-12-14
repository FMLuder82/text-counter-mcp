
import sqlite3
from datetime import datetime, timezone

DB_PATH = "notes.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def save_note(text: str) -> dict:
    created_at = datetime.now(timezone.utc).isoformat()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (text, created_at)
        )

        note_id = cursor.lastrowid

    return {
        "id": note_id,
        "text": text,
        "created_at": created_at
    }


def search_notes(query: str) -> list:
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            """
            SELECT id, text, created_at
            FROM notes
            WHERE text LIKE ?
            ORDER BY id DESC
            """,
            (f"%{query}%",)
        ).fetchall()

    return [
        {
            "id": row[0],
            "text": row[1],
            "created_at": row[2]
        }
        for row in rows
    ]


init_db()
