from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.add_backpack_btn = page.locator("#add-to-cart-sauce-labs-backpack")
        self.cart_badge = page.locator("#shopping_cart_container")

    def add_backpack_to_cart(self):
        self.add_backpack_btn.click()

    def open_cart(self):
        self.cart_badge.click()

    def open_item_by_name(self, item_name):
        self.page.get_by_text(item_name).click()