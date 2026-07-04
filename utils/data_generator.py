"""Генератор динамических тестовых данных с использованием Faker."""

from datetime import datetime, timedelta
from faker import Faker
from models.booking import Booking, BookingDates

fake = Faker()

def generate_booking_dates(days_in_future: int = 1, duration: int = 5) -> BookingDates:
    """Генерирует динамические даты заезда и выезда."""
    checkin_dt = datetime.now() + timedelta(days=days_in_future)
    checkout_dt = checkin_dt + timedelta(days=duration)
    return BookingDates(
        checkin=checkin_dt.strftime("%Y-%m-%d"),
        checkout=checkout_dt.strftime("%Y-%m-%d"),
    )

def generate_booking(additional_needs: str = "Breakfast") -> Booking:
    """Генерирует полную валидную модель Booking с динамическими данными."""
    return Booking(
        firstname=fake.first_name(),
        lastname=fake.last_name(),
        totalprice=fake.random_int(min=50, max=1500),
        depositpaid=fake.boolean(),
        bookingdates=generate_booking_dates(),
        additionalneeds=additional_needs,
    )
