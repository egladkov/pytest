"""Тесты проверки доступности сервиса (Health check)."""

import allure
import pytest

from api.booking_client import BookingClient

@allure.feature("Проверка доступности")
class TestPing:

    @allure.story("Ping сервиса")
    @allure.title("Проверка доступности эндпоинта ping возвращает 201 Created")
    @pytest.mark.smoke
    def test_ping_health_check(self, api_client: BookingClient):
        response = api_client.ping()

        assert response.status_code == 201
