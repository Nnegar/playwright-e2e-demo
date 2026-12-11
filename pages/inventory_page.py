from playwright.sync_api import Page




class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.locator('[data-test="logout-sidebar-link"]')
        
        
    def add_to_cart(self, product_name: str):
        self.page.locator(f'[data-test=add-to-cart-{product_name}]').click()
        
    def remove_from_cart(self, product_name: str):
        self.page.locator(f'[data-test=remove-{product_name}]').click()
        
    def logout(self):
        self.menu_button.click()
        self.logout_link.click()