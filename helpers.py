import allure
import requests
import random
import string
from urls import Urls


def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


class StellarBurgersAPI:

    @staticmethod
    @allure.step("Отправка запроса на создание (регистрацию) пользователя")
    def register_user(payload):
        return requests.post(Urls.REGISTER, data=payload)

    @staticmethod
    @allure.step("Отправка запроса на авторизацию (логин) пользователя")
    def login_user(payload):
        return requests.post(Urls.LOGIN, data=payload)

    @staticmethod
    @allure.step("Отправка запроса на удаление пользователя")
    def delete_user(token):
        headers = {"Authorization": token}
        return requests.delete(Urls.USER, headers=headers)

    @staticmethod
    @allure.step("Отправка запроса на создание заказа")
    def create_order(payload, token=None):
        headers = {"Authorization": token} if token else None
        return requests.post(Urls.ORDERS, headers=headers, data=payload)

    @staticmethod
    @allure.step("Отправка запроса на получение списка ингредиентов")
    def get_ingredients():
        return requests.get(Urls.INGREDIENTS)