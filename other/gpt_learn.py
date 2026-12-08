import json
import pytest
from ..api.api_client import get_post_by_id, create_new_post, get_user_by_id, update_post, delete_post
import os


@pytest.fixture
def active_users_data():
    data = [
        {"name": "Ольга", "is_active": True},
        {"name": "Иван", "is_active": False},
        {"name": "Пётр", "is_active": True}
    ]
    return data

def check_post_title(title):
    if len(title) > 10:
        return True
    else:
        return False

# Мы говорим: "Создай переменную 'text' и переменную 'expected_result'"
@pytest.mark.parametrize("text, expected_result", [
    ("Короткий", False),                   # Первая итерация: текст короткий, ждем False
    ("Очень длинный заголовок", True),      # Вторая итерация: текст длинный, ждем True
    ("Ровнооролд", False)                 # Третья итерация: ровно 10 букв, ждем False
])
def test_check_post_title_param(text, expected_result):
    # Тест запустится ТРИ раза! Каждое значение подставится в скобки:
    result = check_post_title(text)
    assert result == expected_result

def test_check_post_title():
    result_long = check_post_title("ОЧень длинный заголвоок поста")
    assert result_long == True
    result_short = check_post_title("мало")
    assert result_short == False


def check_user_permissions(user_data):
    if "admin" in user_data and user_data["admin"] == True:
        return True
    return False

@pytest.mark.parametrize("user_dict, expected",  [
    ({"username": "max", "admin": True}, True),                  
    ({"username": "leo", "admin": False}, False),      
    ({"username": "anon"}, False)                
])

def test_check_user_permissions(user_dict, expected):
    result = check_user_permissions(user_dict)
    assert result == expected

def find_post_by_id(posts_list, post_id):
    for post in posts_list:
        if post["id"] == post_id:
            return post
    return None

@pytest.mark.parametrize("search_id, expected_title", [
    (1, "Первый пост"),   # Ищем ID=1, ждем заголовок "Первый пост"
    (5, "Нужный пост"),   # Ищем ID=5, ждем заголовок "Нужный пост"
    (99, None)            # Ищем ID=99, такого нет, поэтому ждем None
])

def test_find_post_by_id_param(search_id, expected_title):
    # Наша общая база постов для всех запусков:
    mock_posts = [
        {"id": 1, "title": "Первый пост", "body": "Текст 1"},
        {"id": 5, "title": "Нужный пост", "body": "Текст 5"},
        {"id": 10, "title": "Другой пост", "body": "Текст 10"}
    ]
    result = find_post_by_id(mock_posts, search_id)
    if expected_title is None:
        assert result is None
    else:
        assert result is not None
        assert result["title"] == expected_title


def count_active_users(users_list):
    count = 0
    for user in users_list: 
        if user["is_active"] == True:
            count += 1
    return count


def test_count_active_users(active_users_data):
    result = count_active_users(active_users_data)
    assert result == 2

    empty_users = []
    result1 = count_active_users(empty_users)
    assert result1 == 0


def can_checkout(items_list):
    for items in items_list:
        if items["available"] == False:
            return False
    return True

good_cart = [
    {"name": "apple", "available": True},
    {"name": "orange", "available": True}
]
bad_cart = [
    {"name": "berry", "available": False},
    {"name": "bread", "available": True}
]

@pytest.mark.parametrize("name1, state1", [
    (good_cart, True),
    (bad_cart, False)
])

def test_can_chekout(name1, state1):
    result = can_checkout(name1)
    assert result == state1


def test_get_post_success():
    res = get_post_by_id(1)
    assert res.status_code == 200
    post_data = res.json()
    assert post_data["userId"] == 1


def test_create_post_success():
    res = create_new_post(201, "body", "user_id")
    assert res.status_code == 201
    res_data = res.json()
    assert "id" in res_data
    assert res_data["title"] == 201
    
def test_get_user_success():
    res = get_user_by_id(2)
    assert res.status_code == 200
    post_data = res.json()
    assert "name" in post_data

def test_update_post_success():
    res = update_post(1, "new", "body", 2)
    assert res.status_code == 200
    post_data = res.json()
    assert post_data["title"] == "new"

def test_delete_post():
    res = delete_post(1)
    assert res.status_code == 200
    post_data = res.json()
    assert len(post_data) == 0