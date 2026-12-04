# utils/helpers.py

def log_response(response):
    """Выводит в консоль статус и тело ответа."""
    print(f"\n--- Запрос: {response.request.method} {response.request.url}")
    print(f"--- Статус: {response.status_code}")
    print(f"--- Ответ: {response.text[:200]}...")  # первые 200 символов