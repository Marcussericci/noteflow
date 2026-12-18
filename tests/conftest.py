import pytest 
import src.database
import src.config as cfg 


@pytest.fixture(autouse=True)
def clean_db(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"
    monkeypatch.setattr(cfg, "DB_PATH", test_db)
    src.database.init_db()
    yield