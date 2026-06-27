import allure
import pytest
import requests
from urls import Urls


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self, create_user_and_delete):
        _, response = create_user_and_delete

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Ошибка при создании уже зарегистрированного пользователя")
    def test_create_duplicate_user_fails(self, create_user_and_delete):
        user_data, _ = create_user_and_delete

        # Пытаемся создать пользователя с теми же данными во второй раз
        response_duplicate = requests.post(Urls.REGISTER, data=user_data)

        assert response_duplicate.status_code == 403
        assert response_duplicate.json()["message"] == "User already exists"

    @allure.title("Ошибка при создании пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field_fails(self, generate_user_data, missing_field):
        user_data = generate_user_data
        user_data[missing_field] = ""  # Оставляем поле пустым

        response = requests.post(Urls.REGISTER, data=user_data)

        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"