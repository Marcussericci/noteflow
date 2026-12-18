from src import notes

def test_create_and_get_note():
    nid = notes.create_note("Заголовок", "Содержимое", None)
    n = notes.get_note(nid)
    assert n.title == "Заголовок"
    assert n.content == "Содержимое"

def test_list_notes():
    notes.create_note("A", "1")
    notes.create_note("Б", "2")
    assert len(notes.list_notes()) == 2

def test_delete_note():
    nid = notes.create_note("Удаляемая", "x")
    assert notes.delete_note(nid) is True
    assert notes.get_note(nid) is None