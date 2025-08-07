import requests
import allure
from data import BASE_URL, CREATE_AD_URL


class CreateAdMethods: 

    @allure.step("Создание объявления")
    def create_ad(self, headers, files):
        response = requests.post(f'{BASE_URL}{CREATE_AD_URL}', headers=headers, files=files) 
        id_ad = response.json()["id"]
        return response.json(), response.status_code, id_ad


    @staticmethod
    def convert_json_to_format_data(data):
        return {key: (None, str(value)) for key, value in data.items()}
    