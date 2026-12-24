from src.database import get_connection
from src.models import Note

def _rows_to_notes(rows) -> list[Note]:
    return [Note(id=r["id"], title=r["title"], content=r["content"], category_id=r["category_id"]) for r in rows]

def find_notes(query: str | None = None, tag: str | None = None) -> list[Note]:
    if query is not None and query.strip() == "":
        return []
    """Поиск заметок по тексту и/или тегу."""
    sql = "SELECT n.* FROM notes n"
    params: list = []
    if tag:
        sql += " JOIN note_tags nt ON n.id = nt.note_id JOIN tags t ON t.id = nt.tag_id WHERE lower(t.name) = lower(?)"
        params.append(tag)
    if query:
        like = f"%{query}%"
        sql += " AND (lower(n.title) LIKE lower(?) OR lower(n.content) LIKE lower(?))" if params else " WHERE lower(n.title) LIKE lower(?) OR lower(n.content) LIKE lower(?)"
        params += [like, like]
    sql += " ORDER BY n.created_at DESC"
    conn = get_connection()
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return _rows_to_notes(rows)