from pages.base_page import BasePage

class ItemPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.add_to_cart_btn = page.locator('[data-test="add-to-cart"]')
        self.cart_link = page.locator(".shopping_cart_link")

    def add_to_cart(self):
        self.add_to_cart_btn.click()

    def open_cart(self):
        self.cart_link.click()