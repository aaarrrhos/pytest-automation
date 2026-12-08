import json
import requests
import pytest
import os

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

def test_variables():
    # Подготовка данных (Arrange)
    expected_status = 200
    actual_status = 200

    # Проверка (Assert)
    assert actual_status == expected_status

#тест проверки соединения
def test_string_concatation():
    enter_text = "Hello, World"
    expected_text = "Hello," + " World"

    assert enter_text == expected_text

def test_number_comparison():
    number1 = 5
    number2 = 5
    result = 25

    assert number1 * number2 == result

def test_bool():
    word1 = True
    word2 = False

    assert word1 != word2

def get_status_message(status_code):
    """Возвращает сообщение для HTTP-статус кода."""
    if status_code == 200:
        return "Success"
    elif status_code == 404:
        return "Not Found"
    else:
        return "Error"

def test_get_status_message():
    assert get_status_message(200) == "Success"
    assert get_status_message(404) == "Not Found"
    assert get_status_message(500) == "Error"
    assert get_status_message(302) == "Error"

def classify_number(number):
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"

def test_classify_number():
    assert classify_number(2) == "positive", "Тест на позитив прошел"
    assert classify_number(-4) == "negative"
    assert classify_number(0) == "zero"


def is_valid_email(email):
    """Проверяет, содержит ли email символ @."""
    if "@" in email:
        return True
    else:
        return False

def check_all_emails(emails):
    """Проверяет, все ли email в списке валидны."""
    for email in emails:
        if not is_valid_email(email):
            return False   # если хоть один невалиден, сразу возвращаем False
    return True   # если все прошли цикл, значит все валидны

def test_check_all_emails():
    valid_emails = ["test@example.com", "user@domain.com", "admin@site.org"]
    invalid_emails = ["test@example.com", "user", "admin@site.org"]

    assert check_all_emails(valid_emails) == True
    assert check_all_emails(invalid_emails) == False

def get_first_element(lst):
    if lst:
        return lst[0]
    else:
        return None

def test_get_first_element():
    my_list = [1, 2, 3, 4, 5, 6]
    empty_list = []

    assert get_first_element(my_list) == 1
    assert get_first_element(empty_list) is None

def count_positive(numbers):
    count = 0 
    for num in numbers:
        if num > 0:
            count = count + 1
    return count


def filter_even(numbers):
    result = []
    for num in numbers:
        if num % 2 == 0:
            result.append(num)
    return result

def test_filter_even():
    assert filter_even([1, 2, 3, 4]) == [2, 4]
    assert filter_even([1, 3, 5]) == []
    assert filter_even([2, 4, 6]) == [2, 4, 6]

def contains_value(items, value):
    for item in items:
        if item == value:
            return True
    return False

def test_contains_value():
    assert contains_value([1, 2, 3], 2) == True
    assert contains_value([1, 2, 3], 5) == False
    assert contains_value([], 1) == False



def product_of_list(numbers):
    if not numbers: return 1
    product = 1
    for num in numbers:
        product *= num
    return product

def test_product_of_list():
    assert product_of_list([1, 2, 3]) == 6
    assert product_of_list([5, 10]) == 50
    assert product_of_list([]) == 1
    assert product_of_list([-1, 4]) == -4

def square_numbers(numbers):
    if not numbers: 
        return []
    result = []
    for num in numbers:
        result.append(num **2)
    return result

def test_square_numbers():
    assert square_numbers([1, 2, 3]) == [1, 4, 9]
    assert square_numbers([-1, 5, 0]) == [1, 25, 0]
    assert square_numbers([]) == []

def find_index(items, value):
    for index, item in enumerate(items):
        if item == value:
         return index
    return -1

def test_find_index():
    assert find_index([10, 20, 30], 20) == 1
    assert find_index([10, 20, 30], 50) == -1
    assert find_index([], 5) == -1
    assert find_index([7, 7, 7], 7) == 0  # первое вхождение

def get_value_by_key(data, key, default=None):
    return data.get(key, default)


def test_get_value_by_key():
    my_dict = {"name": "Alice", "age": 30}

    assert get_value_by_key(my_dict, "name") == "Alice"
    assert get_value_by_key(my_dict, "email") is None
    
def get_keys(dictionary):
    result = []
    for key in dictionary:
       result.append(key)
    return result

def test_get_keys():
    assert get_keys({"a": 1, "b": 2}) == ["a", "b"]
    assert get_keys({}) == []

def get_value(dictionary, key):
    if key in dictionary:
        for value in dictionary.values():
            return(value)
    return "not found"
    

def test_get_value():
    data = {"a": 1, "b": 2}
    assert get_value(data, "a") == 1
    assert get_value(data, "c") == "not found"

def has_key(dictionary, key):
    if key in dictionary:
        for key in dictionary.values():
            return True
    return False

def test_has_key():
    data = {"name": "Alice"}
    assert has_key(data, "name") == True
    assert has_key(data, "age") == False

def count_pairs(dictionary):
    return len(dictionary)

def test_count_pairs():
    assert count_pairs({"a": 1, "b": 2, "c": 3}) == 3
    assert count_pairs({}) == 0

def create_dict(keys, values):
    result = {}
    for i in range(len(keys)):
        result[keys[i]] = values[i]
    return result
    
def test_create_dict():
    keys = ["name", "age"]
    values = ["Alice", 30]
    assert create_dict(keys, values) == {"name": "Alice", "age": 30}

def list_to_dict(item):
    result = {}
    for i in item:
        result[i] = len(i)

    return result

def load_user(path) -> dict:
    import json
    with open(path, "r", encoding="utf-8") as file:
        user_read = json.load(file)
    return user_read

def test_load_user():
    user = load_user("tests/user_data.json")

    assert "username" in user
    assert user["email"] == "alice@example.com"
    assert user["age"] == 28


def filter_users(users, min_age):
    result = []
    for user in users:
        if user["age"] >= min_age:
            result.append(user)
    return result

def test_filter_users():
    users = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 20},
    {"name": "Charlie", "age": 25}
]

    expected = [
    {"name": "Alice", "age": 30},
    {"name": "Charlie", "age": 25}
]
    result = filter_users(users, 25)
    assert result == expected

def get_user_names(users):
    result = []
    for user in users:
            result.append(user["name"])
    return result

def test_get_user_names():
        users = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 20},
    {"name": "Charlie", "age": 25}
]
        expected = ["Alice", "Bob", "Charlie"]
        result = get_user_names(users)
        assert result == expected

def find_user_by_email(users, email):
    for user in users:
        if user["email"] == email:
            return user
    return None
    
def test_find_user_by_email():
    users = [
        {"name": "Alice", "email": "testmail1"},
        {"name": "Bob", "email": "bob@example.com"},
        {"name": "Charlie", "email": "charlie@example.com"}
    ]
    # Случай, когда email найден
    result = find_user_by_email(users, "testmail1")
    assert result == {"name": "Alice", "email": "testmail1"}

    # Случай, когда email не найден
    result = find_user_by_email(users, "unknown@example.com")
    assert result is None

def sum_even(numbers):
    if not numbers: return 0
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total = total + num
    return total

def test_sum_even():
    assert sum_even([1, 2, 3, 4]) == 6
    assert sum_even([1, 3, 5]) == 0
    assert sum_even([2, 4, 6]) == 12
    assert sum_even([]) == 0

def get_positive_numbers(numbers):
    result = []
    for num in numbers:
        if num > 0:
            result.append(num)
    return result

def test_get_positive_numbers():

    assert get_positive_numbers([1, 2, 3]) == [1, 2, 3]

def has_value(dictionary, value):
    for values in dictionary.values():
        if values == value:
            return True
    return False

def test_has_value():
    data = {"a": 1, "b": 2, "c": 3}
    assert has_value(data, 2) == True
    assert has_value(data, 5) == False
    assert has_value({}, 1) == False

def invert_dict(dictionary):
    result = {}
    for key, value in dictionary.items():
        result[value] = key
    return result

def test_invert_dict():
    assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}
    assert invert_dict({}) == {}
    assert invert_dict({"x": 10}) == {10: "x"}

def get_city(person):
    city = person.get("address", {}).get("city")
    return city

def test_get_city():
    person = {
        "name": "Alice",
        "address": {
            "city": "New York",
            "zip": "10001"
        }
    }
    assert get_city(person) == "New York"
    assert get_city({"name": "Bob"}) is None

def get_age(person):
    age = person.get("age")
    return age

def test_get_age():
    person = {"name": "Alice", "age": 30}
    assert get_age(person) == 30
    assert get_age({"name": "Bob"}) is None


def get_value_or_default(dictionary, key , default):
    value = dictionary.get(key, default)
    return value

def test_get_value_or_default():
    data = {"a": 1, "b": 2}
    assert get_value_or_default(data, "a", 0) == 1
    assert get_value_or_default(data, "c", 0) == 0
    assert get_value_or_default(data, "b", "missing") == 2

def has_key(dictionary, key):
    for hask in dictionary:
        if hask == key:
            return True
    return False

def test_has_key():
    data = {"name": "Alice", "age": 30}
    assert has_key(data, "name") == True
    assert has_key(data, "email") == False
    assert has_key({}, "anything") == False

def count_keys_with_value(dictionary, value):
    count = 0
    for key in dictionary.values():
        if key == value:
            count = count +1
        if key == {}:
            count = count +0
    return count

def test_count_keys_with_value():
    data = {"a": 1, "b": 2, "c": 1, "d": 3}
    assert count_keys_with_value(data, 1) == 2
    assert count_keys_with_value(data, 2) == 1
    assert count_keys_with_value(data, 5) == 0
    assert count_keys_with_value({}, 1) == 0

def create_dict_from_keys(keys, default_value):
    result = {}
    for key in keys:
            result[key] = default_value
    return result

def test_create_dict_from_keys():
    assert create_dict_from_keys(["a", "b", "c"], 0) == {"a": 0, "b": 0, "c": 0}
    assert create_dict_from_keys([], 5) == {}
    assert create_dict_from_keys(["x"], None) == {"x": None}

def parse_json(json_string):
    import json
    result = json.loads(json_string)
    return result

def test_parse_json():
    json_string = '{"name": "Alice", "age": 30}'
    result = parse_json(json_string)
    assert result == {"name": "Alice", "age": 30}
    assert result["name"] == "Alice"
    assert result["age"] == 30

def read_json_file(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data

def test_read_json_file():
    data = read_json_file("tests/user_data.json")
    assert data["username"] == "alice"
    assert data["age"] == 28
    assert data["email"] == "alice@example.com"

def write_json_file(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file)


def test_write_json_file():
    data = {"key": "value", "number": 123}
    write_json_file("output.json", data)
    
    with open("output.json", "r", encoding="utf-8") as file:
        loaded_data = json.load(file)
    
    assert loaded_data == data

def get_username_from_json(json_string):
    data = json.loads(json_string)
    return data.get("username")

def test_get_username_from_json():
    json_str = '{"username": "alice", "age": 28}'
    assert get_username_from_json(json_str) == "alice"

def get_nasted_name(json_string):
    data = json.loads(json_string)
    return data.get("user", {}).get("name", {})

def test_get_nasted_name():
    json_str = '{"user": {"name": "Bob", "age": 25}}'
    assert get_nasted_name(json_str) == "Bob"

def get_city_from_company(json_string):
    data = json.loads(json_string)
    return data.get("company", None).get("address", None).get("city", None)

#def get_city_from_company(json_string): 
    data = json.loads(json_string)
    company = data["company"]
    address = company["address"]
    city = address["city"]
    return city # тоже самое что и выше, но написано по другому

def test_get_city_from_company():
    json_str = '{"company": {"name": "Acme", "address": {"city": "Springfield", "zip": "12345"}}}'
    assert get_city_from_company(json_str) == 'Springfield'

def get_user_name(user_id):
    # 1. Формируем URL, подставляя user_id через f-строку
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    # 2. Отправляем GET-запрос
    response = requests.get(url)

    # 3. Проверяем статус-код ответа
    if response.status_code == 200:
        # 4. Преобразуем JSON-ответ в словарь и берём значение по ключу "name"
        return response.json()["name"]

    # 5. Если статус не 200 (например, 404), возвращаем None
    return None

def test_get_user_name():
    assert get_user_name(1) == "Leanne Graham"
    assert get_user_name(999) is None  

def make_greeting(name):
    user = name
    return f"Привет, {user}!"

def test_make_greeting():
    assert make_greeting("Alice") == "Привет, Alice!"
    assert make_greeting("Bob") == "Привет, Bob!"

def make_user_url(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    return url

def test_make_user_url():
    assert make_user_url(1) == "https://jsonplaceholder.typicode.com/users/1"
    assert make_user_url(42) == "https://jsonplaceholder.typicode.com/users/42"

def create_post(title, body, user_id):
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    response = requests.post(url, json=payload)
    return response

def test_create_post():
    response = create_post("Заголовок", "Текст поста", 1)

    # Проверяем статус-код
    assert response.status_code == 201

    # Преобразуем ответ в словарь
    data = response.json()

    # Проверяем, что данные совпадают с тем, что мы отправили
    assert data["title"] == "Заголовок"
    assert data["body"] == "Текст поста"
    assert data["userId"] == 1

    # Проверяем, что сервер присвоил id
    assert "id" in data

def create_post(title, body, user_id):
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {
        "title": title, 
        "body": body, 
        "userId": user_id
    }
    response = requests.post(url, json=data)
    if response.status_code == 201:
        return response.json()
    return None

def test_create_post():
    result = create_post("Тест", "Описание", 1)
    assert result is not None
    assert result["title"] == "Тест"
    assert result["body"] == "Описание"
    assert result["userId"] == 1
    assert "id" in result

def test_create_post_with_bad_data():
    # Если отправить пустое тело, сервер всё равно создаст пост,
    # но мы проверим, что функция обрабатывает ошибку
    result = create_post("", "", 0)
    assert result is not None  # для jsonplaceholder это ок

def create_post_with_token(title, body, user_id, token):
    url = "https://jsonplaceholder.typicode.com/posts"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {token}" #тут так, потому что токену нужно значени.
    }
    token
    data = {
        "title": title, 
        "body": body, 
        "userId": user_id
    }
    response = requests.post(url, json=data, headers=headers)
    return response.json()

def test_create_post_with_token():
    result = create_post_with_token("Пост", "Текст", 1, "test_token_123")
    assert result is not None
    assert result["title"] == "Пост"

@pytest.fixture
def user_data():
    return {"name": "Alice", "email": "alice@example.com", "age": 30}

def test_user_name(user_data):
    assert user_data["name"] == "Alice"

def test_user_email(user_data):
    assert "@" in user_data["email"] 

@pytest.fixture
def temp_json_file():
    path = "temp.json"
    with open(path, "w") as f:
        json.dump({"key": "value"}, f)
    yield path
    os.remove(path)

def test_temp_json_file(temp_json_file):
    with open("temp.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    assert data["key"] == "value"

def is_even(numbers):
    if numbers % 2 == 0:
        return True
    else:
        return False

@pytest.mark.parametrize("numbers, expected", [
    (2, True),
    (3, False),
    (0, True),
    (15, False),
    (-4, True),
])

def test_is_even(numbers, expected):
    assert is_even(numbers) == expected
