from src import search, notes

def test_search_by_text():
    notes.create_note("Покупки", "Купить хлеб")
    notes.create_note("Работа", "Отчёт")
    result = search.search_notes("хлеб")
    assert len(result) == 1
    assert result[0].title == "Покупки"