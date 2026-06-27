import pytest
import requests
import random
import string
from urls import Urls


def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


@pytest.fixture
def generate_user_data():
    """Генерирует случайные данные для регистрации пользователя."""
    return {
        "email": f"{generate_random_string()}@yandex.ru",
        "password": generate_random_string(),
        "name": generate_random_string()
    }


@pytest.fixture
def create_user_and_delete(generate_user_data):
    """Создает пользователя, возвращает его данные, а после теста удаляет."""
    user_data = generate_user_data
    response = requests.post(Urls.REGISTER, data=user_data)

    yield user_data, response

    # Очистка (Teardown): удаляем пользователя после завершения теста
    try:
        token = response.json().get("accessToken")
        if token:
            requests.delete(Urls.USER, headers={"Authorization": token})
    except Exception:
        pass  # Если пользователь не создался, игнорируем ошибку удаления


@pytest.fixture
def get_ingredient_hash():
    """Получает валидный хеш ингредиента с сервера."""
    response = requests.get(Urls.INGREDIENTS)
    ingredients = response.json().get("data")
    return ingredients[0].get("_id")