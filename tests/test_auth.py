import allure
import pytest

from api.booking_client import BookingClient
from config import config
from models.auth import AuthResponse, AuthBadCredentialsResponse

@allure.feature("Авторизация")
class TestAuthentication:

    @allure.story("Успешная авторизация")
    @allure.title("Получение токена с валидными учётными данными")
    @pytest.mark.smoke
    @pytest.mark.auth
    def test_create_auth_token_success(self, api_client: BookingClient):
        response = api_client.create_token(
            username=config.DEFAULT_USERNAME,
            password=config.DEFAULT_PASSWORD
        )

        assert response.status_code == 200
        auth_data = AuthResponse.model_validate(response.json())
        assert isinstance(auth_data.token, str)
        assert len(auth_data.token) > 0

    @allure.story("Неуспешная авторизация")
    @allure.title("Запрос авторизации с невалидными данными возвращает ошибку 'Bad credentials'")
    @pytest.mark.negative
    @pytest.mark.auth
    @pytest.mark.parametrize(
        "username, password",
        [
            ("invalid_user", "password123"),
            ("admin", "wrong_pass"),
            ("", ""),
        ],
    )
    def test_create_auth_token_invalid_credentials(self, api_client: BookingClient, username: str, password: str):
        response = api_client.create_token(username=username, password=password)

        assert response.status_code == 200
        bad_creds = AuthBadCredentialsResponse.model_validate(response.json())
        assert bad_creds.reason == "Bad credentials"
