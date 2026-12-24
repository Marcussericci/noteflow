from src import export
from pathlib import Path

def test_export_json(tmp_path, monkeypatch):
    import src.config as cfg
    cfg.EXPORT_DIR = tmp_path
    path = export.export_notes("json")
    assert path.exists()
    assert path.suffix == ".json"