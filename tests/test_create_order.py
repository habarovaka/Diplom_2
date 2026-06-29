import allure
from helpers import StellarBurgersAPI


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Успешное создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients_success(self, create_user_and_delete, get_ingredient_hash):
        _, user_response = create_user_and_delete
        token = user_response.json().get("accessToken")
        payload = {"ingredients": [get_ingredient_hash]}
        response = StellarBurgersAPI.create_order(payload, token)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth_success(self, get_ingredient_hash):
        payload = {"ingredients": [get_ingredient_hash]}
        response = StellarBurgersAPI.create_order(payload)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Ошибка при создании заказа без ингредиентов")
    def test_create_order_without_ingredients_fails(self, create_user_and_delete):
        _, user_response = create_user_and_delete
        token = user_response.json().get("accessToken")
        payload = {"ingredients": []}  # Пустой список
        response = StellarBurgersAPI.create_order(payload, token)
        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Ошибка при создании заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_ingredient_hash_fails(self, create_user_and_delete):
        _, user_response = create_user_and_delete
        token = user_response.json().get("accessToken")
        payload = {"ingredients": ["invalid_hash_12345"]}
        response = StellarBurgersAPI.create_order(payload, token)
        assert response.status_code == 500