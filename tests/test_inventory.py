from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_cart_badge(inventory_page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_text("1")
    inventory_page.remove_from_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_count(0)
    
    
def test_logout(inventory_page, page: Page):
    inventory_page.logout()
    login_page = LoginPage(page)
    expect(login_page.login_button).to_be_visible()
    page.goto("https://www.saucedemo.com/inventory.html")
    expect(login_page.error).to_have_text("Epic sadface: You can only access '/inventory.html' when you are logged in.")