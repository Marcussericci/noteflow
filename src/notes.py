from typing import List, Optional
from src.database import get_connection
from src.models import Note

def create_note(title: str, content: str, category_id: Optional[int] = None) -> int:
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO notes (title, content, category_id) VALUES (?, ?, ?)",
        (title, content, category_id),
    )
    conn.commit()
    note_id = cur.lastrowid
    conn.close()
    return note_id

def get_note(note_id: int) -> Optional[Note]:
    conn = get_connection()
    row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    conn.close()
    if row is None:
        return None
    return Note(id=row["id"], title=row["title"], content=row["content"], category_id=row["category_id"])

def list_notes(category_id: int | None = None) -> list[Note]:
    conn = get_connection()
    if category_id is not None:
        rows = conn.execute(
            "SELECT * FROM notes WHERE category_id = ? ORDER BY created_at DESC",
            (category_id,),
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM notes ORDER BY created_at DESC").fetchall()
    conn.close()
    return [Note(id=r["id"], title=r["title"], content=r["content"], category_id=r["category_id"]) for r in rows]

def update_note(note_id: int, title: str, content: str, category_id: Optional[int]) -> bool:
    conn = get_connection()
    cur = conn.execute(
        "UPDATE notes SET title = ?, content = ?, category_id = ?, updated_at = datetime('now') WHERE id = ?",
        (title, content, category_id, note_id),
    )
    conn.commit()
    updated = cur.rowcount > 0
    conn.close()
    return updated

def delete_note(note_id: int) -> bool:
    conn = get_connection()
    cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted
