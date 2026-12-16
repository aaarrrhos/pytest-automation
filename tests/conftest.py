import pytest
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.item_page import ItemPage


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
