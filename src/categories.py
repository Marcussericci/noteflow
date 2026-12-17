from src.database import get_connection
from src.models import Category

def create_category(name: str) -> int:
    conn = get_connection()
    cur = conn.execute("INSERT INTO categories (name) VALUES (?)", (name,))
    conn.commit()
    cat_id = cur.lastrowid
    conn.close()
    return cat_id

def list_categories() -> list[Category]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM categories ORDER BY name").fetchall()
    conn.close()
    return [Category(id=r["id"], name=r["name"]) for r in rows]

def delete_category(category_id: int) -> bool:
    conn = get_connection()
    cur = conn.execute("DELETE FROM categories WHERE id = ?", (category_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted