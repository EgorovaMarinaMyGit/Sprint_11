import allure
from methods.edit_ad_methods import EditAdMethods
from data import ad_data, ad_data_edit_fields


class TestEditAd:


    @allure.title("Редактирование объявления авторизованным пользователем")
    def test_edit_own_ad_of_user(self, login_user_fixture):
        email, login, access_token = login_user_fixture
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        editted_ad = EditAdMethods()
        files = editted_ad.convert_json_to_format_data(ad_data)
        response, status_code, id_ad = editted_ad.create_ad(headers, files)
        files = editted_ad.convert_json_to_format_data(ad_data_edit_fields)
        response, status_code = editted_ad.edit_ad(headers, files, id_ad)

        assert status_code == 200


    @allure.title("Редактирование объявления, созданного другим пользователем")
    def test_edit_ad_of_another_user(self, login_user_fixture):
        # создаём первого пользователя и логинимся
        email, login, access_token_1 = login_user_fixture
        headers_1 = {
            'Authorization': f'Bearer {access_token_1}'
        }
        ad = EditAdMethods()
        files_1 = ad.convert_json_to_format_data(ad_data)
        # создаём объявление у первого пользователя
        response, status_code, id_ad = ad.create_ad(headers_1, files_1)

        # создаём второго пользователя и логинимся
        response, status_code, email, password = ad.create_user_success()
        params = {
            "email": email,
            "password": password
        }
        access_token_2 = ad.user_login_success(params)
        headers_2 = {
            'Authorization': f'Bearer {access_token_2}'
        }
        # пытаемся отредактировать объявление первого пользователя, используя id его объявления
        files_2 = ad.convert_json_to_format_data(ad_data_edit_fields)
        response, status_code = ad.edit_ad(headers_2, files_2, id_ad)
        message = "Оффер не найден или у вас нет прав на его редактирование"
        assert status_code == 401 and response["message"] == message


        