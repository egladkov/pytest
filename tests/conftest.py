from typing import Generator, Tuple
import pytest

from api.booking_client import BookingClient
from models.auth import AuthResponse
from models.booking import Booking, BookingResponse
from utils.data_generator import generate_booking

@pytest.fixture(scope="session")
def api_client() -> BookingClient:
    """Инициализация API-клиента."""
    return BookingClient()

@pytest.fixture(scope="session")
def auth_token(api_client: BookingClient) -> str:
    """Получает и валидирует токен авторизации один раз за сессию."""
    response = api_client.create_token()
    assert response.status_code == 200, f"Не удалось авторизоваться: {response.text}"
    auth_data = AuthResponse.model_validate(response.json())
    return auth_data.token

@pytest.fixture(scope="function")
def created_booking(
    api_client: BookingClient, auth_token: str
) -> Generator[Tuple[int, Booking], None, None]:
    """Создаёт новое бронирование перед тестом и удаляет его после."""
    new_booking = generate_booking()
    response = api_client.create_booking(new_booking)
    assert response.status_code == 200, f"Ошибка при создании бронирования: {response.text}"
    
    booking_res = BookingResponse.model_validate(response.json())
    booking_id = booking_res.bookingid
    
    yield booking_id, new_booking
    
    # Удаление созданного бронирования после завершения теста
    api_client.delete_booking(booking_id=booking_id, token=auth_token)