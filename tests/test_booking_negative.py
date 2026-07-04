from typing import Tuple
import allure
import pytest

from api.booking_client import BookingClient
from models.booking import Booking
from utils.data_generator import generate_booking

@allure.feature("Управление бронированиями")
@allure.story("Негативные кейсы и граничные значения")
@pytest.mark.negative
class TestBookingNegative:

    @allure.title("Попытка PUT обновления без токена авторизации возвращает 403 Forbidden")
    def test_update_booking_without_token(self, api_client: BookingClient, created_booking: Tuple[int, Booking]):
        booking_id, _ = created_booking
        payload = generate_booking()

        response = api_client.update_booking(
            booking_id=booking_id,
            booking_data=payload,
            token=None,
        )

        assert response.status_code == 403

    @allure.title("Попытка PUT обновления с невалидным токеном возвращает 403 Forbidden")
    def test_update_booking_invalid_token(self, api_client: BookingClient, created_booking: Tuple[int, Booking]):
        booking_id, _ = created_booking
        payload = generate_booking()

        response = api_client.update_booking(
            booking_id=booking_id,
            booking_data=payload,
            token="invalid_token_xyz_123",
        )

        assert response.status_code == 403

    @allure.title("Попытка DELETE удаления без токена возвращает 403 Forbidden")
    def test_delete_booking_without_token(self, api_client: BookingClient, created_booking: Tuple[int, Booking]):
        booking_id, _ = created_booking

        response = api_client.delete_booking(booking_id=booking_id, token=None)

        assert response.status_code == 403

    @allure.title("GET запрос несуществующего ID бронирования возвращает 404 Not Found")
    def test_get_non_existent_booking(self, api_client: BookingClient):
        non_existent_id = 99999999

        response = api_client.get_booking(non_existent_id)

        assert response.status_code == 404

    @allure.title("DELETE запрос несуществующего ID возвращает 404 Not Found или 405 Method Not Allowed")
    def test_delete_non_existent_booking(self, api_client: BookingClient, auth_token: str):
        non_existent_id = 99999999

        response = api_client.delete_booking(booking_id=non_existent_id, token=auth_token)

        assert response.status_code in [404, 405]
