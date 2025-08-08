import requests
import allure
from data import BASE_URL, REGISTER_URL, LOGIN_URL, CREATE_AD_URL, EDIT_AD_URL
from helper.helper_random_data_user import generate_random_string


class EditAdMethods:

    @allure.step("Создание объявления")
    def create_ad(self, headers, files):
        response = requests.post(f'{BASE_URL}{CREATE_AD_URL}', headers=headers, files=files) 
        id_ad = response.json()["id"]
        return response.json(), response.status_code, id_ad


    @allure.step("Редактирование поля объявления")
    def edit_ad(self, headers, files, id_ad):
        response = requests.patch(f'{BASE_URL}{EDIT_AD_URL}{id_ad}', headers=headers, files=files)
        return response.json(), response.status_code 
    

    @staticmethod
    def convert_json_to_format_data(data):
        return {key: (None, str(value)) for key, value in data.items()}
    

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


    @allure.step("Авторизация ранее созданного пользователя")
    def user_login_success(self, params):
        response = requests.post(f'{BASE_URL}{LOGIN_URL}', data=params)
        access_token = response.json()["token"]["access_token"]
        return access_token