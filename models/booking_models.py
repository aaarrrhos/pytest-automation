from pydantic import BaseModel

# 1. Контракт ответа при авторизации (POST /auth)
class AuthResponse(BaseModel):
    token: str

# 2. Вложенный объект с датами заезда и выезда
class BookingDates(BaseModel):
    checkin: str
    checkout: str

# 3. Основная структура данных бронирования
class BookingData(BaseModel):
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None  # Поле может отсутствовать (None)

# 4. Контракт ответа при создании брони (POST /booking)
class CreateBookingResponse(BaseModel):
    bookingid: int
    booking: BookingData
