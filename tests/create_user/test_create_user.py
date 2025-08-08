import allure
from methods.create_user_methods import CreateUsersMethods


class TestCreateUser:

    @allure.title("Создание пользователя")
    def test_create_user(self):
        user = CreateUsersMethods()  
        response, status_code, login, password = user.create_user_success()
        assert status_code == 201


    @allure.title("Создание пользователя с таким же email")
    def test_create_user_with_the_same_email(self):
        user = CreateUsersMethods() 
        response, status_code, email, password = user.create_user_success()
        params_create = {
            "email": email,
            "password": password
        }
        response, status_code, email, password = user.create_user_success(params_create)
        message = "Почта уже используется"
        assert status_code == 400 and response["message"] == message