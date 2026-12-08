import requests

response = requests.get("https://jsonplaceholder.typicode.com/users")
print(response.status_code)
print(response.json()[0]["name"])




url = "https://jsonplaceholder.typicode.com/posts"
payload = {
    "title": "Мой первый пост",
    "body": "Это содержимое поста",
    "userId": 1
}

response = requests.post(url, json=payload)

print(response.status_code)     # 201
print(response.json())