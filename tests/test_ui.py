import pytest
import allure
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_open_login_page(login_page):
    login_page.open()
    assert login_page.page.title() == "Swag Labs"

def test_successful_login(login_page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(login_page.page).to_have_url("https://www.saucedemo.com/inventory.html")

@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("standard_user", "wrong_pass", "Epic sadface: Username and password do not match any user in this service"),
        ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
        ("", "secret_sauce", "Epic sadface: Username is required"),
    ],
)

def test_login_errors(login_page, username, password, expected_error):
    login_page.open()
    login_page.login(username, password)
    expect(login_page.error_message).to_have_text(expected_error)


def test_login_add_to_cart(auth_user, inv_page):
    inv_page.add_backpack_to_cart()
    expect (inv_page.cart_badge).to_have_text("1")

def test_backpack_in_cart(page, cart_with_backpack):
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect (cart_with_backpack.backpack).to_have_text("Sauce Labs Backpack")

def test_full_purchase(cart_with_backpack, checkout):
    cart_with_backpack.click_checkout()
    checkout.enter_data("Ivan", "Ivanow", "1234")
    checkout.finish_checkout()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")

@pytest.mark.parametrize(
        "first_name, last_name, zip, expected_error", [
            ("", "Ivanov", "1234", "Error: First Name is required"),
            ("Ivan", "", "1234", "Error: Last Name is required"),
            ("Ivan", "Ivanov", "", "Error: Postal Code is required")

        ]
)

def test_checkout_validation(cart_with_backpack, checkout, first_name, last_name, zip, expected_error):
    cart_with_backpack.click_checkout()
    checkout.enter_data(first_name, last_name, zip)
    expect(checkout.error_message).to_have_text(expected_error)

@pytest.mark.parametrize(
        "item_name", [
            "Sauce Labs Backpack", 
            "Sauce Labs Bike Light"

        ]
)

def test_purchase_form_page(auth_user, inv_page, item_name, item_page, checkout, cart_page):
    inv_page.open_item_by_name(item_name)
    item_page.add_to_cart()
    item_page.open_cart()
    cart_page.click_checkout()
    checkout.enter_data("first_name", "last_name", "zip")
    checkout.finish_checkout()
    expect(checkout.complete_header).to_have_text("Thank you for your order!") 



@allure.feature("UI: корзина")
@allure.title("Удаление товара из корзины")
@allure.severity(allure.severity_level.CRITICAL)
def test_check_item_remove(auth_user, inv_page, cart_page):
    with allure.step("добавляем рюкзак в корзину"):
        inv_page.add_backpack_to_cart()
    with allure.step("добавляем фонарик в корзину"):
        inv_page.add_light_to_cart()
    with allure.step("удаляем рюкзак из корзины"):
        inv_page.remove_item_by_name("Sauce Labs Backpack")
    with allure.step("удаляем фонарик из корзины"):
        inv_page.remove_item_by_name("Sauce Labs Bike Light")
    with allure.step("ожидаем что нет товаров"):
        expect(inv_page.shoping_cart_badge).to_be_hidden()
    with allure.step("открываем корзину"):
        inv_page.open_cart()
    with allure.step("ожидаем что в корзине пусто"):
        expect(cart_page.cart_items).to_have_count(0)

def test_sort_price(auth_user, inv_page):
    inv_page.sort_item_by_asc_price()
    actual_prices = inv_page.get_all_prices()
    assert actual_prices == sorted(actual_prices)
    assert len(actual_prices) > 0