from src.database import get_connection
from src.models import Tag

def create_tag(name: str) -> int:
    conn = get_connection()
    cur = conn.execute("INSERT INTO tags (name) VALUES (?)", (name,))
    conn.commit()
    tag_id = cur.lastrowid
    conn.close()
    return tag_id

def list_tags() -> list[Tag]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM tags ORDER BY name").fetchall()
    conn.close()
    return [Tag(id=r["id"], name=r["name"]) for r in rows]

def add_tag_to_note(note_id: int, tag_id: int) -> None:
    conn = get_connection()
    conn.execute("INSERT OR IGNORE INTO note_tags (note_id, tag_id) VALUES (?, ?)", (note_id, tag_id))
    conn.commit()
    conn.close()

def remove_tag_from_note(note_id: int, tag_id: int) -> None:
    conn = get_connection()
    conn.execute("DELETE FROM note_tags WHERE note_id = ? AND tag_id = ?", (note_id, tag_id))
    conn.commit()
    conn.close()
