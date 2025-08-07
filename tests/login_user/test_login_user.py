import allure
from methods.login_user_methods import LoginUserMethods


class TestLoginUser:

    @allure.title("Успешная регистрация пользователя")
    def test_login_user(self, create_user_fixture):
        user = LoginUserMethods() 
        email, password = create_user_fixture
        params = {
            "email": email,
            "password": password
        }
        response, status_code = user.user_login_success(params)

        assert status_code == 201