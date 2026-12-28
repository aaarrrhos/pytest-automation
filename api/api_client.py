
import requests

# Создаем базовый URL как глобальную переменную
BASE_URL = "https://jsonplaceholder.typicode.com"

def get_post_by_id(post_id):
    # Красиво склеиваем базовый URL и путь к конкретному посту
    url = f"{BASE_URL}/posts/{post_id}"
    response = requests.get(url)
    return response

def get_user_by_id(user_id):
    url = f"{BASE_URL}/users/{user_id}"
    response = requests.get(url)
    return response

def create_new_post(title, body, user_id):
    payload = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    url = f"{BASE_URL}/posts"
    response = requests.post(url, json=payload, verify=False)
    return response

def update_post(post_id, title, body, user_id):
    url = f"{BASE_URL}/posts/{post_id}"
    payload = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    response = requests.put(url, json=payload)
    return response

def delete_post(post_id):
    url = f"{BASE_URL}/posts/{post_id}"
    response = requests.delete(url, verify=False)
    return response

def patch_post(post_id, title, body, user_id):
    url = f"{BASE_URL}/booking/{post_id}"
    payload = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    response = requests.post(url, json=payload, verify=False)
    return response