from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.item_name = page.locator(".inventory_item_name")
        self.checkout = page.locator("#checkout")

    def click_checkout(self):
        self.checkout.click()
