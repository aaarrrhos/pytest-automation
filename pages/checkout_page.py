from pages.base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.first_name_input = page.get_by_placeholder("First Name")
        self.last_name_input = page.get_by_placeholder("Last Name")
        self.zip_input = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name = "Continue")
        self.finish_button = page.get_by_role("button", name = "finish")
        self.complete_header = page.locator(".complete-header")
        self.error_message = page.locator('[data-test="error"]')

    def enter_data(self, first_name, last_name, zip):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.zip_input.fill(zip)
        self.continue_button.click()

    def finish_checkout(self):
        self.finish_button.click()

