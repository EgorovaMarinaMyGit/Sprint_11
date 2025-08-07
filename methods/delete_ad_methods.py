import requests
import allure
from data import BASE_URL, CREATE_AD_URL, EDIT_AD_URL, DELETE_URL


class DeleteAdMethods:


    @allure.step("Создание объявления")
    def create_ad(self, headers, files):
        response = requests.post(f'{BASE_URL}{CREATE_AD_URL}', headers=headers, files=files) 
        id_ad = response.json()["id"]
        return response.json(), response.status_code, id_ad


    @allure.step("Редактирование поля объявления")
    def edit_ad(self, headers, files, id_ad):
        response = requests.patch(f'{BASE_URL}{EDIT_AD_URL}{id_ad}', headers=headers, files=files)
        return response.json(), response.status_code 
    

    @allure.step("Удаление объявления")
    def delete_ad(self, headers, files, id_ad):
        response = requests.delete(f'{BASE_URL}{DELETE_URL}/{id_ad}', headers=headers, files=files) 
        return response.json(), response.status_code
    

    @staticmethod
    def convert_json_to_format_data(data):
        return {key: (None, str(value)) for key, value in data.items()}