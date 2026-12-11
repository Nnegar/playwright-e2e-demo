from playwright.sync_api import Page




class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.locator('[data-test="logout-sidebar-link"]')
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.prices=page.locator('[data-test="inventory-item-price"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        
        
    def add_to_cart(self, product_name: str):
        self.page.locator(f'[data-test=add-to-cart-{product_name}]').click()
        
    def remove_from_cart(self, product_name: str):
        self.page.locator(f'[data-test=remove-{product_name}]').click()
        
    def logout(self):
        self.menu_button.click()
        self.logout_link.click()
        
    def sort_by_price_low_to_high(self):
        self.sort_dropdown.select_option(value="lohi")
        
    def get_prices(self) -> list[float]:
        prices = self.prices.all_inner_texts()
        prices_in_number = []
        for price in prices:
            prices_in_number.append(float(price.replace("$","")))
        return prices_in_number
    
    def open_cart(self):
        self.cart_link.click()