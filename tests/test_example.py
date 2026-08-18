def test_addition():
    """Проверяем, что 2 + 2 = 4."""
    assert 2 + 2 == 4

def test_string_upper():
    """Проверяем метод upper()."""
    assert "hello".upper() == "HELLO"

def test_list_lenght():
    assert len([1, 2, 3]) == 3

def test_string_startswith():
    assert "python".startswith("py")