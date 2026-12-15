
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


def search_notes(query: str, limit: int = 10) -> list:
    limit = max(1, min(limit, 100))

    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            """
            SELECT id, text, created_at
            FROM notes
            WHERE text LIKE ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (f"%{query}%", limit)
        ).fetchall()

    return [
        {
            "id": row[0],
            "text": row[1],
            "created_at": row[2]
        }
        for row in rows
    ]


def list_notes(limit: int = 10) -> list:
    limit = max(1, min(limit, 100))

    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            """
            SELECT id, text, created_at
            FROM notes
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    return [
        {
            "id": row[0],
            "text": row[1],
            "created_at": row[2]
        }
        for row in rows
    ]


def delete_note(note_id: int) -> dict:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "DELETE FROM notes WHERE id = ?",
            (note_id,)
        )

        deleted = cursor.rowcount > 0

    return {
        "id": note_id,
        "deleted": deleted
    }


init_db()
