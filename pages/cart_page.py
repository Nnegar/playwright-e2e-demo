from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.item_names = page.locator('[data-test="inventory-item-name"]')
        self.continue_shopping = page.locator('[data-test="continue-shopping"]')
        self.checkout_button = page.locator('[data-test="checkout"]')
        
    def get_item_names(self) -> list[str]:
        return self.item_names.all_text_contents()
    
    def checkout(self):
        self.checkout_button.click()