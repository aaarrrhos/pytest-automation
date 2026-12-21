from api.booking_client import BookingClient
from models.booking_models import AuthResponse, CreateBookingResponse

def test_create_token():
    client = BookingClient()
    response = client.create_token()
    assert response.status_code == 200
    AuthResponse.model_validate(response.json())

def test_create_booking():
    client = BookingClient()
    booking_data = {
        "firstname": "Ivan",
        "lastname": "Ivanov",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2025-02-02"
        },
        "additionalneeds": "Breakfast"
    }
    response = client.create_booking(booking_data)
    assert response.status_code == 200
    data = CreateBookingResponse.model_validate(response.json())
    assert data.booking.firstname == "Ivan"
    assert data.booking.bookingdates.checkin == "2026-01-01"
    assert data.booking.bookingdates.checkout == "2025-02-02"


