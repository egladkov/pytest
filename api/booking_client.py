"""API-клиент для взаимодействия с сервисом Restful Booker."""

from typing import Any, Dict, Optional, Union
import requests

from api.base_client import BaseClient
from config import config
from models.booking import Booking

class BookingClient(BaseClient):

    def create_token(
        self,
        username: str = config.DEFAULT_USERNAME,
        password: str = config.DEFAULT_PASSWORD,
    ) -> requests.Response:
        """POST /auth - Создание токена авторизации."""
        return self.request(
            method="POST",
            endpoint="/auth",
            json_data={"username": username, "password": password},
        )

    def get_booking_ids(self, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """GET /booking - Получение списка ID бронирований с опциональной фильтрацией."""
        return self.request(method="GET", endpoint="/booking", params=params)

    def get_booking(self, booking_id: int, accept_header: str = "application/json") -> requests.Response:
        """GET /booking/:id - Получение информации о бронировании по ID."""
        return self.request(
            method="GET",
            endpoint=f"/booking/{booking_id}",
            headers={"Accept": accept_header},
        )

    def create_booking(self, booking_data: Union[Booking, dict]) -> requests.Response:
        """POST /booking - Создание нового бронирования."""
        payload = booking_data.model_dump() if isinstance(booking_data, Booking) else booking_data
        return self.request(method="POST", endpoint="/booking", json_data=payload)

    def update_booking(
        self,
        booking_id: int,
        booking_data: Union[Booking, dict],
        token: Optional[str] = None,
    ) -> requests.Response:
        """PUT /booking/:id - Обновление бронирования (требует токен авторизации)."""
        cookies = {"token": token} if token else None
        payload = booking_data.model_dump() if isinstance(booking_data, Booking) else booking_data
        return self.request(
            method="PUT",
            endpoint=f"/booking/{booking_id}",
            cookies=cookies,
            json_data=payload,
        )

    def patch_booking(
        self,
        booking_id: int,
        booking_data: Any,
        token: Optional[str] = None,
    ) -> requests.Response:
        """PATCH /booking/:id - Частичное обновление бронирования (требует токен авторизации)."""
        cookies = {"token": token} if token else None
        payload = (
            booking_data.model_dump(exclude_unset=True)
            if hasattr(booking_data, "model_dump")
            else booking_data
        )
        return self.request(
            method="PATCH",
            endpoint=f"/booking/{booking_id}",
            cookies=cookies,
            json_data=payload,
        )

    def delete_booking(self, booking_id: int, token: Optional[str] = None) -> requests.Response:
        """DELETE /booking/:id - Удаление бронирования (требует токен авторизации)."""
        cookies = {"token": token} if token else None
        return self.request(
            method="DELETE",
            endpoint=f"/booking/{booking_id}",
            cookies=cookies,
        )

    def ping(self) -> requests.Response:
        """GET /ping - Проверка доступности сервиса."""
        return self.request(method="GET", endpoint="/ping")
