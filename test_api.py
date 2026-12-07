import pytest
import requests

from data import USER_IDS

@pytest.mark.parametrize("user_id", USER_IDS)
def test_get_user(base_url, user_id):
    response = requests.get(f"{base_url}/users/{user_id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == user_id

def test_get_invalid_post(base_url):
    response = requests.get(f"{base_url}/posts/9999")
    assert response.status_code == 404

def test_delete_post(new_post_id):
    assert isinstance(new_post_id, int)

def test_get_info(base_url):
    response = requests.get(f"{base_url}/users/1")
    assert response.status_code == 200
    data = response.json() 
    print("Имя: ", data["name"])
    print("Email: ", data["email"])


def test_create_user(base_url):
    new_user = {"name": "Ivan", "username": "ivan_test"}
    response = requests.post(f"{base_url}/users", json=new_user)
    assert response.status_code == 201