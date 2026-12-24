import pytest
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.item_page import ItemPage
from api.booking_client import BookingClient
from models.booking_models import AuthResponse


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def auth_user(login_page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    return login_page


@pytest.fixture
def inv_page(page):
    return InventoryPage(page)


@pytest.fixture
def cart_page(page):
    return CartPage(page)


@pytest.fixture
def checkout(page):
    return CheckoutPage(page)

@pytest.fixture
def cart_with_backpack(auth_user, inv_page, cart_page):
    inv_page.add_backpack_to_cart()
    inv_page.open_cart()
    return cart_page

@pytest.fixture
def item_page(page):
    return ItemPage(page)

@pytest.fixture(scope="session")
def api_client():
    return BookingClient()

@pytest.fixture(scope="session")
def auth_token(api_client):
    token = api_client.create_token()
    response = AuthResponse.model_validate(token.json())
    return response.token

