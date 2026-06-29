import pytest
from helpers import StellarBurgersAPI, generate_random_string

@pytest.fixture
def generate_user_data():
    return {
        "email": f"{generate_random_string()}@yandex.ru",
        "password": generate_random_string(),
        "name": generate_random_string()
    }

@pytest.fixture
def create_user_and_delete(generate_user_data):
    user_data = generate_user_data
    response = StellarBurgersAPI.register_user(user_data)
    yield user_data, response
    try:
        token = response.json().get("accessToken")
        if token:
            StellarBurgersAPI.delete_user(token)
    except Exception:
        pass

@pytest.fixture
def cleanup_tokens():
    tokens = []
    yield tokens
    for token in tokens:
        StellarBurgersAPI.delete_user(token)

@pytest.fixture
def get_ingredient_hash():
    response = StellarBurgersAPI.get_ingredients()
    ingredients = response.json().get("data")
    return ingredients[0].get("_id")