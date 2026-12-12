from playwright.sync_api import Page,Locator


class CheckoutPage:
    def __init__(self, page: Page):
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.error = page.locator('[data-test="error"]')
        self.cancel = page.locator('[data-test="cancel"]')
        self.subtotal_label = page.locator('[data-test="subtotal-label"]')
        self.tax = page.locator('[data-test="tax-label"]')
        self.total = page.locator('[data-test="total-label"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.thank_you = page.locator('[data-test="complete-header"]')
        self.back_home=page.locator('[data-test="back-to-products"]')
        self.generate_pdf = page.locator('[data-test="generate-pdf-order"]')
        self.item_prices = page.locator('[data-test="inventory-item-price"]')
        self.continue_button = page.locator('[data-test="continue"]')
        
    def fill_info(self, first:str, last:str, postal:str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        
        
    def continue_(self):
        self.continue_button.click()
        
    def finish(self):
        self.finish_button.click()
        
    def get_amount(self, locator: Locator) -> float:
        return float(locator.inner_text().split('$')[1])
    
    def get_item_prices(self) -> list[float]:
        prices = self.item_prices.all_text_contents()
        return [float(price.replace("$","")) for price in prices]
        

        
        
        