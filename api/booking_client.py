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

    def update_booking(self, booking_id: int, booking_data: dict, token: str):
        url = f"{self.base_url}/booking/{booking_id}"
        headers = {"Cookie": f"token={token}"}
        response = requests.put(url, json=booking_data, headers=headers)
        return response

    def delete_booking(self, booking_id: int, token: str):
        url = f"{self.base_url}/booking/{booking_id}"
        headers = {"Cookie": f"token={token}"}
        response = requests.delete(url, headers=headers)
        return response

    def patch_post(self, booking_id: int, booking_data: dict, token: str):
        url = f"{self.base_url}/booking/{booking_id}"
        headers = {"Cookie": f"token={token}"}
        response = requests.patch(url, json=booking_data, headers=headers)
        return response