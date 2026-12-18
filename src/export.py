import csv
import json
from pathlib import Path
from src.database import get_connection
from src.config import EXPORT_DIR

def export_notes(format: str = "json") -> Path:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    conn = get_connection()
    rows = conn.execute("SELECT * FROM notes ORDER BY id").fetchall()
    conn.close()
    notes = [dict(r) for r in rows]

    if format == "json":
        path = EXPORT_DIR / "notes.json"
        path.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")
    elif format == "csv":
        path = EXPORT_DIR / "notes.csv"
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "title", "content", "category_id", "created_at", "updated_at"])
            writer.writeheader()
            writer.writerows(notes)
    else:
        raise ValueError(f"Неподдерживаемый формат: {format}")
    return path