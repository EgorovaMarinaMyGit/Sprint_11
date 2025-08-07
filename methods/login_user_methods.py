import requests
import allure
from data import BASE_URL, LOGIN_URL


class LoginUserMethods:


    @allure.step("Авторизация ранее созданного пользователя")
    def user_login_success(self, params):
        response = requests.post(f'{BASE_URL}{LOGIN_URL}', data=params)
        return response.json(), response.status_code