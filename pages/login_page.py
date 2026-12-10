import pytest
from pages.base_page import BasePage

def login_to_site(page, username, password):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name = "Login").click()

class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name = "Login")

    def open(self):
        self.page.goto("https://www.saucedemo.com/") 

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        

