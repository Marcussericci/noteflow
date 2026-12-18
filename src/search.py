from src.database import get_connection
from src.models import Note

def search_notes(query: str) -> list[Note]:
    like = f"%{query}%"
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM notes WHERE title LIKE ? OR content LIKE ? ORDER BY created_at DESC",
        (like, like),
    ).fetchall()
    conn.close()
    return [Note(id=r["id"], title=r["title"], content=r["content"], category_id=r["category_id"]) for r in rows]

def search_notes_by_tag(tag_name: str) -> list[Note]:
    conn = get_connection()
    rows = conn.execute("""
        SELECT n.* FROM notes n
        JOIN note_tags nt ON n.id = nt.note_id
        JOIN tags t ON t.id = nt.tag_id
        WHERE t.name = ?
        ORDER BY n.created_at DESC
    """, (tag_name,)).fetchall()
    conn.close()
    return [Note(id=r["id"], title=r["title"], content=r["content"], category_id=r["category_id"]) for r in rows
    ]