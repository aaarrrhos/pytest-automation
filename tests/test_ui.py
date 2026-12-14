import pytest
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

def test_locked_out_user(login_page):
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    error_message = login_page.page.get_by_text("Epic sadface: Sorry, this user has been locked out.")
    expect(error_message).to_be_visible()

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


