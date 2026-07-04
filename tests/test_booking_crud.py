from typing import Tuple
import allure
import pytest

from api.booking_client import BookingClient
from models.booking import Booking, BookingResponse, BookingPatch, BookingIdItem
from utils.data_generator import generate_booking

@allure.feature("Управление бронированиями")
class TestBookingCRUD:

    @allure.story("Создание бронирования")
    @allure.title("Создание нового бронирования с валидными данными (POST)")
    @pytest.mark.smoke
    @pytest.mark.crud
    @pytest.mark.booking
    def test_create_booking(self, api_client: BookingClient, auth_token: str):
        new_booking = generate_booking()

        response = api_client.create_booking(new_booking)

        assert response.status_code == 200
        result = BookingResponse.model_validate(response.json())
        assert result.bookingid > 0
        assert result.booking.firstname == new_booking.firstname
        assert result.booking.lastname == new_booking.lastname
        assert result.booking.totalprice == new_booking.totalprice

        api_client.delete_booking(booking_id=result.bookingid, token=auth_token)

    @allure.story("Чтение бронирования")
    @allure.title("Получение бронирования по ID (GET)")
    @pytest.mark.smoke
    @pytest.mark.crud
    @pytest.mark.booking
    def test_get_booking_by_id(self, api_client: BookingClient, created_booking: Tuple[int, Booking]):
        booking_id, expected_booking = created_booking

        response = api_client.get_booking(booking_id)

        assert response.status_code == 200
        fetched_booking = Booking.model_validate(response.json())
        assert fetched_booking.firstname == expected_booking.firstname
        assert fetched_booking.lastname == expected_booking.lastname
        assert fetched_booking.totalprice == expected_booking.totalprice

    @allure.story("Чтение бронирования")
    @allure.title("Фильтрация списка ID бронирований по имени и фамилии")
    @pytest.mark.booking
    def test_get_booking_ids_filtered(self, api_client: BookingClient, created_booking: Tuple[int, Booking]):
        booking_id, booking = created_booking
        params = {"firstname": booking.firstname, "lastname": booking.lastname}

        response = api_client.get_booking_ids(params=params)

        assert response.status_code == 200
        items = [BookingIdItem.model_validate(item) for item in response.json()]
        matched_ids = [item.bookingid for item in items]
        assert booking_id in matched_ids

    @allure.story("Обновление бронирования")
    @allure.title("Полное обновление существующего бронирования (PUT)")
    @pytest.mark.crud
    @pytest.mark.booking
    def test_update_booking_put(self, api_client: BookingClient, auth_token: str, created_booking: Tuple[int, Booking],):
        booking_id, _ = created_booking
        updated_payload = generate_booking(additional_needs="Vegan Dinner")

        response = api_client.update_booking(
            booking_id=booking_id,
            booking_data=updated_payload,
            token=auth_token,
        )

        assert response.status_code == 200
        updated_booking = Booking.model_validate(response.json())
        assert updated_booking.firstname == updated_payload.firstname
        assert updated_booking.lastname == updated_payload.lastname
        assert updated_booking.totalprice == updated_payload.totalprice
        assert updated_booking.additionalneeds == "Vegan Dinner"

    @allure.story("Частичное обновление бронирования")
    @allure.title("Частичное изменение полей бронирования (PATCH)")
    @pytest.mark.crud
    @pytest.mark.booking
    def test_patch_booking_patch(self, api_client: BookingClient, auth_token: str, created_booking: Tuple[int, Booking],):
        booking_id, original_booking = created_booking
        patch_payload = BookingPatch(firstname="UpdatedFirst", totalprice=888)

        response = api_client.patch_booking(
            booking_id=booking_id,
            booking_data=patch_payload,
            token=auth_token,
        )

        assert response.status_code == 200
        patched_booking = Booking.model_validate(response.json())
        assert patched_booking.firstname == "UpdatedFirst"
        assert patched_booking.totalprice == 888
        assert patched_booking.lastname == original_booking.lastname

    @allure.story("Удаление бронирования")
    @allure.title("Удаление бронирования по ID (DELETE)")
    @pytest.mark.smoke
    @pytest.mark.crud
    @pytest.mark.booking
    def test_delete_booking(self, api_client: BookingClient, auth_token: str):
        new_booking = generate_booking()
        create_res = api_client.create_booking(new_booking)
        booking_id = BookingResponse.model_validate(create_res.json()).bookingid

        delete_res = api_client.delete_booking(booking_id=booking_id, token=auth_token)

        assert delete_res.status_code in [201, 200]

        # Проверяем, что запись больше не существует
        get_res = api_client.get_booking(booking_id)
        assert get_res.status_code == 404
