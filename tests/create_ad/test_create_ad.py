import allure
from methods.create_ad_methods import CreateAdMethods
from data import ad_data


class TestCreateAd:

    @allure.title("Создание объявления авторизованным пользователем")
    def test_create_ad(self, login_user_fixture):
        email, login, access_token = login_user_fixture
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        ad = CreateAdMethods()
        files = ad.convert_json_to_format_data(ad_data)
        response, status_code, id_ad = ad.create_ad(headers, files)
        assert status_code == 201 



        