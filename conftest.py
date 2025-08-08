import pytest
import requests
from data import ad_data, BASE_URL, REGISTER_URL, LOGIN_URL
from helper.helper_random_data_user import generate_random_string
from methods.create_ad_methods import CreateAdMethods


# фикстура создания пользователя и регистрация
@pytest.fixture()
def create_user_fixture():
    # Генерируем уникальные данные для пользователя
    email = generate_random_string(10) + "@mail.ru"
    password = generate_random_string(10)

    # Регистрация пользователя
    params = {
        "email": email,
        "password": password,
        "submitPassword": password
    }
    response = requests.post(f'{BASE_URL}{REGISTER_URL}', data=params)
    assert response.status_code in [200, 201], f"Registration failed with status code {response.status_code}: {response.text}"
    return email, password


# фикстура авторизации пользователя
@pytest.fixture()
def login_user_fixture(create_user_fixture):
    email, password = create_user_fixture
    params = {
            "email": email,
            "password": password
        }
    response = requests.post(f'{BASE_URL}{LOGIN_URL}', data=params)
    access_token = response.json()["token"]["access_token"]
    return email, password, access_token
