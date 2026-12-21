import requests

class BookingClient:
    def __init__(self):
        self.base_url = "https://restful-booker.herokuapp.com"

    def create_token(self, username: str = "admin", password: str = "password123"):
        payload = {
            "username": username,
            "password": password
        
        }
        url = f"{self.base_url}/auth"
        response = requests.post(url, json=payload)
        return response

    def create_booking(self, booking_data: dict):
        url = f"{self.base_url}/booking"
        response = requests.post(url, json=booking_data)
        return response

    def get_booking(self, booking_id: int):
        url = f"{self.base_url}/booking/{booking_id}"
        response = requests.get(url)
        return response
