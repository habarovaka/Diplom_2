import allure
import pytest
from helpers import StellarBurgersAPI


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self, generate_user_data, cleanup_tokens):
        user_data = generate_user_data
        response = StellarBurgersAPI.register_user(user_data)
        token = response.json().get("accessToken")
        if token:
            cleanup_tokens.append(token)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Ошибка при создании уже зарегистрированного пользователя")
    def test_create_duplicate_user_fails(self, generate_user_data, cleanup_tokens):
        user_data = generate_user_data
        first_response = StellarBurgersAPI.register_user(user_data)
        token = first_response.json().get("accessToken")
        if token:
            cleanup_tokens.append(token)
        response_duplicate = StellarBurgersAPI.register_user(user_data)
        assert response_duplicate.status_code == 403
        assert response_duplicate.json()["message"] == "User already exists"

    @allure.title("Ошибка при создании пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field_fails(self, generate_user_data, missing_field):
        user_data = generate_user_data
        user_data[missing_field] = ""
        response = StellarBurgersAPI.register_user(user_data)
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"