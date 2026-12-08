# tests/test_users.py

from api.client import get_user, create_post

def test_get_user(existing_user):
    """Проверяем, что пользователь получен и имя совпадает."""
    assert existing_user is not None
    assert existing_user["name"] == "Leanne Graham"

def test_create_post():
    """Проверяем создание поста."""
    response = create_post("Заголовок", "Текст", 1)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Заголовок"