from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.item_names = page.locator('[data-test="inventory-item-name"]')
        
    def get_item_names(self) -> list[str]:
        return self.item_names.all_text_contents()