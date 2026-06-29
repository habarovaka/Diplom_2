import allure
from helpers import StellarBurgersAPI


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_existing_user_success(self, create_user_and_delete):
        user_data, _ = create_user_and_delete
        payload = {"email": user_data["email"], "password": user_data["password"]}
        response = StellarBurgersAPI.login_user(payload)
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()

    @allure.title("Ошибка входа с неверным логином или паролем")
    def test_login_wrong_credentials_fails(self, create_user_and_delete):
        user_data, _ = create_user_and_delete
        payload = {"email": user_data["email"], "password": "wrong_password123"}
        response = StellarBurgersAPI.login_user(payload)
        assert response.status_code == 401
        assert response.json()["success"] is False