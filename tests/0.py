def add_three(number):
    result = number + 3
    return result

def test_add_three():
    result = add_three(3)
    assert result == 6