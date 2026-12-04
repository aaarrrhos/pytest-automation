# api/client.py

import requests
from config.settings import BASE_URL, TIMEOUT

def get_user(user_id):
    """Получить пользователя по ID."""
    url = f"{BASE_URL}/users/{user_id}"
    response = requests.get(url, timeout=TIMEOUT)
    return response

def create_post(title, body, user_id):
    """Создать новый пост."""
    url = f"{BASE_URL}/posts"
    data = {"title": title, "body": body, "userId": user_id}
    response = requests.post(url, json=data, timeout=TIMEOUT)
    return response