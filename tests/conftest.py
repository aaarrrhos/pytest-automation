# tests/conftest.py

import pytest
from api.client import get_user

@pytest.fixture
def user_id():
    """Возвращает ID существующего пользователя."""
    return 1

@pytest.fixture
def existing_user(user_id):
    """Возвращает данные пользователя с ID=1."""
    response = get_user(user_id)
    if response.status_code == 200:
        return response.json()
    return None

@pytest.fixture
def active_users_data():
    data = [
        {"name": "Ольга", "is_active": True},
        {"name": "Иван", "is_active": False},
        {"name": "Пётр", "is_active": True}
    ]
    print("\n--- СТАРТ ФИКСТУРЫ: Готовим список пользователей ---")
    yield data
    print("\n--- КОНЕЦ ФИКСТУРЫ: Очищаем память / прибираемся ---")

@pytest.fixture
def valid_cart():
    data_valid = [
        {"name": "apple", "available": True},
        {"name": "orange", "available": True},
        {"name": "bread", "available": True},
    ]
    yield data_valid

@pytest.fixture
def invalid_cart():
    data_invalid = [
        {"name": "berry", "available": False},
        {"name": "bread", "available": True}
    ]
    yield data_invalid
