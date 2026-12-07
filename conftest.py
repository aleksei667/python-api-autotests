import pytest
import requests

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture
def new_post_id(base_url):
    new_post = {"title": "Test", "body": "Body", "userId": 1}

    response = requests.post(f"{base_url}/posts", json=new_post)
    data = response.json()

    print(f"\n[Setup] Создан пост с ID: {data['id']}")

    new_post_id = data['id']

    yield data['id']

    print("[Teardown] Пост удален")

    response = requests.delete(f"{base_url}/posts/{new_post_id}")
