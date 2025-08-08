import allure
from methods.delete_ad_methods import DeleteAdMethods
from data import ad_data


class TestDeleteAd:


    @allure.title("Удаление объявления авторизованным пользователем")
    def test_delete_ad(self, login_user_fixture):
        email, login, access_token = login_user_fixture
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        ad = DeleteAdMethods()
        files = ad.convert_json_to_format_data(ad_data)
        response, status_code, id_ad = ad.create_ad(headers, files)
        response, status_code = ad.delete_ad(headers, files, id_ad)

        assert status_code == 200