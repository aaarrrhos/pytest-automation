import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_open_login_page(page):
    login_page = LoginPage(page)
    login_page.open()
    assert page.title() == "Swag Labs"

def test_successful_login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_locked_out_user(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    error_message = page.get_by_text("Epic sadface: Sorry, this user has been locked out.")
    expect(error_message).to_be_visible()

def test_login_add_to_cart(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inv_page = InventoryPage(page)
    inv_page.add_backpack_to_cart()
    expect (inv_page.cart_badge).to_have_text("1")

def test_backpack_in_cart(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inv_page = InventoryPage(page)
    inv_page.add_backpack_to_cart()
    inv_page.open_cart()
    cart_page = CartPage(page)
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect (cart_page.item_name).to_have_text("Sauce Labs Backpack")

def test_full_purchase(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inv_page = InventoryPage(page)
    inv_page.add_backpack_to_cart()
    inv_page.open_cart()
    cart_page = CartPage(page)
    cart_page.click_checkout()
    checkout = CheckoutPage(page)
    checkout.enter_data("Ivan", "Ivanow", "1234")
    checkout.finish_checkout()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")


