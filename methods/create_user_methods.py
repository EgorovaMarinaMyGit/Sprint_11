import requests
import allure
from data import BASE_URL, REGISTER_URL
from helper.helper_random_data_user import generate_random_string


class CreateUsersMethods:


    @allure.step("Регистрация пользователя")
    def create_user_success(self, params= None):
        if params is None:
            params = self.generate_user_data()
        response = requests.post(f'{BASE_URL}{REGISTER_URL}', data=params)
        return response.json(), response.status_code, params['email'], params['password']
    

    @staticmethod
    def generate_user_data():
        # генерируем логин и пароль пользователя
        email = generate_random_string(10) + "@mail.ru"
        password = generate_random_string(10)
        return {
            "email": email,
            "password": password,
            "submitPassword": password
        }
