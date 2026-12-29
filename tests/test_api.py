import pytest
import allure
from api.booking_client import BookingClient
from models.booking_models import AuthResponse, CreateBookingResponse, BookingData

def test_create_token(api_client):
    response = api_client.create_token()
    assert response.status_code == 200
    AuthResponse.model_validate(response.json())

def test_create_booking(api_client):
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
    response = api_client.create_booking(booking_data)
    assert response.status_code == 200
    data = CreateBookingResponse.model_validate(response.json())
    assert data.booking.firstname == "Ivan"
    assert data.booking.bookingdates.checkin == "2026-01-01"
    assert data.booking.bookingdates.checkout == "2025-02-02"

@allure.feature("API: бронирование")
@allure.title("Запрашиваем бронирование по ID")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_booking_by_id(api_client):
    with allure.step("подготовка данных для создания бронирования"):
        booking_data = {
        "firstname": "Petr",
        "lastname": "Petrov",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2025-02-02"
        },
        "additionalneeds": "Breakfast"
    }
    with allure.step("создание бронирования"):
        response = api_client.create_booking(booking_data)
    with allure.step("ответ с созданными данными"):
        data = CreateBookingResponse.model_validate(response.json())
    booking_id = data.bookingid
    with allure.step("получение ID созданного бронирования"):
        response = api_client.get_booking(booking_id)
    data_get = BookingData.model_validate(response.json())
    with allure.step("получили ответ от сервера о получении ID"):
        assert response.status_code == 200
    with allure.step("ID созданного бронирования совпадает с запрошенным"):
        assert data.bookingid == booking_id
    with allure.step("фамилия в запрашиваемом ID бронирования совпадает с тем что было создано"):
        assert data_get.lastname == "Petrov"

def test_update_booking(api_client, auth_token):
    booking_data = {
                "firstname": "Petr",
                "lastname": "Petrov",
                "totalprice": 150,
                "depositpaid": True,
                "bookingdates": {
                    "checkin": "2026-01-01",
                    "checkout": "2025-02-02"
                },
                "additionalneeds": "Breakfast"
            }
    create_response = api_client.create_booking(booking_data)
    data = CreateBookingResponse.model_validate(create_response.json())
    booking_id = data.bookingid
    update_data = {
                "firstname": "Semen",
                "lastname": "Semenov",
                "totalprice": 200,
                "depositpaid": True,
                "bookingdates": {
                    "checkin": "2026-05-01",
                    "checkout": "2025-06-02"
                },
                "additionalneeds": "Breakfast"
            }
    response_update = api_client.update_booking(booking_id, update_data, auth_token)
    assert response_update.status_code == 200
    updated_data = BookingData.model_validate(response_update.json())
    assert updated_data.firstname == "Semen"
    assert updated_data.totalprice == 200

def test_delete_booking(api_client, auth_token):
    new_booking = {
                "firstname": "Petr",
                "lastname": "Petrov",
                "totalprice": 150,
                "depositpaid": True,
                "bookingdates": {
                    "checkin": "2026-01-01",
                    "checkout": "2025-02-02"
                },
                "additionalneeds": "Breakfast"
            }
    create_response = api_client.create_booking(new_booking)
    data = CreateBookingResponse.model_validate(create_response.json())
    booking_id = data.bookingid
    delete_new_booking = api_client.delete_booking(booking_id, auth_token)
    assert delete_new_booking.status_code == 201
    check = api_client.get_booking(booking_id)
    assert check.status_code == 404


def test_delete_booking_invalid_token(api_client):
    response = api_client.delete_booking(1, "fake_token_123")
    assert response.status_code == 403


@pytest.mark.parametrize("invalid_id",[
    0, -1, 9999999
])
def test_get_nonexistent_booking(api_client, invalid_id):
    response = api_client.get_booking(invalid_id)
    assert response.status_code == 404

def test_party_update_booking(api_client, auth_token):
    new_booking = {
                "firstname": "Petr",
                "lastname": "Petrov",
                "totalprice": 150,
                "depositpaid": True,
                "bookingdates": {
                    "checkin": "2026-01-01",
                    "checkout": "2025-02-02"
                },
                "additionalneeds": "Breakfast"
            }
    create_response = api_client.create_booking(new_booking)
    data = CreateBookingResponse.model_validate(create_response.json())
    booking_id = data.bookingid
    update_firstname = {
                "firstname": "Iva",
            }
    put_response = api_client.patch_post(booking_id, update_firstname, auth_token)
    assert put_response.status_code == 200
    data_from_patch = BookingData.model_validate(put_response.json())
    assert data_from_patch.firstname == "Iva"
    assert data_from_patch.lastname == "Petrov"