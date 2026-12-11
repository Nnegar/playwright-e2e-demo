from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_login(page: Page, standard_user,password):
    
    #open the login page
    login_page = LoginPage(page=page)
    login_page.goto()
    login_page.login(standard_user,password)
    expect(InventoryPage(page).title).to_have_text("Products")
    
    
def test_login_wrong_password(page: Page,standard_user):
    login_page = LoginPage(page=page)
    login_page.goto()
    login_page.login(standard_user,"wrong-password")
    expect(login_page.error).to_have_text("Epic sadface: Username and password do not match any user in this service")
    expect(login_page.login_button).to_be_visible()