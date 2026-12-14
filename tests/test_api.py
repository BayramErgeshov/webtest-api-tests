import os

import pytest
import requests

# Задание 3: базовый URL берётся из переменной окружения, по умолчанию - JSONPlaceholder
BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")


def test_print_base_url():
    """Служебный тест: показывает, какой BASE_URL используется в этом запуске."""
    print(f"\nBASE_URL = {BASE_URL} "
          f"(переменная API_BASE_URL {'задана' if 'API_BASE_URL' in os.environ else 'не задана'})")


# Задание 1. Первые GET-тесты
def test_get_post_returns_200():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 500  # специально сломано (задание 6)


def test_get_post_has_expected_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    body = response.json()
    assert body["id"] == 1
    assert "title" in body
    assert "body" in body


# Задание 2. POST-запрос и проверка создания
def test_create_post():
    payload = {
        "title": "Test Post",
        "body": "Created by autotest",
        "userId": 1,
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Post"
    assert "id" in data
    print(f"\nPOST: статус {response.status_code}, сервер присвоил id = {data['id']}, "
          f"Content-Type запроса: {response.request.headers['Content-Type']}")


# Задание 4. Параметризация
@pytest.mark.parametrize("post_id,expected_status", [
    (1, 200),
    (50, 200),
    (999, 404),
])
def test_get_post_status_codes(post_id, expected_status):
    response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)
    assert response.status_code == expected_status


# Домашнее задание из лекции
def test_response_content_type_is_json():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert "application/json" in response.headers["Content-Type"]


def test_get_nonexistent_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/999", timeout=10)
    assert response.status_code == 404
    assert response.json() == {}
