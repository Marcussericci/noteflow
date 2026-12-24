from src import search
def test_empty_search_returns_nothing():
    assert search.find_notes(query="") == []
    assert search.find_notes(query="   ") == []