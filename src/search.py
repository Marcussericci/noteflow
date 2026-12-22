from src import search, notes

def test_search_by_text():
    notes.create_note("Покупки", "Купить хлеб")
    notes.create_note("Работа", "Отчёт")
    results = search.find_notes(query="Хлеб")
    assert len(results) == 1
    assert results[0].title == "Покупки"