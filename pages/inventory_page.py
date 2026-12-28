from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.add_backpack_btn = page.locator("#add-to-cart-sauce-labs-backpack")
        self.add_light_btn = page.locator("#add-to-cart-sauce-labs-bike-light")
        self.cart_badge = page.locator(".shopping_cart_container")
        self.remove_button = page.locator("#remove-sauce-labs-backpack")
        self.shoping_cart_badge = page.locator(".shopping-cart-badge")
        self.sort_list = page.locator(".product_sort_container")
        self.inventory_list = page.locator(".inventory_list")
        self.item_price = page.locator(".inventory_item_price")


    def add_backpack_to_cart(self):
        self.add_backpack_btn.click()

    def add_light_to_cart(self):
        self.add_light_btn.click()

    def open_cart(self):
        self.cart_badge.click()

    def open_item_by_name(self, item_name):
        self.page.get_by_text(item_name).click()

    def remove_item_by_name(self, item_name):
        self.page.locator(f"#remove-{item_name.lower().replace(' ', '-')}").click()

    def sort_item_by_asc_price(self):
        self.sort_list.select_option("Price (low to high)")

    def get_all_prices(self):
        data = self.item_price.all_inner_texts()
        price = []
        for item in data:
            item = float(item.replace("$", ""))
            price.append(item)
        return price

