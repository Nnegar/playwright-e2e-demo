from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import pytest

def test_login(page: Page, standard_user,password):
    
    #open the login page
    login_page = LoginPage(page=page)
    login_page.goto()
    login_page.login(standard_user,password)
    expect(InventoryPage(page).title).to_have_text("Products")
    
@pytest.mark.parametrize(
    "user, password, error_msg",
    [
        ("standard_user","wrong_password","Epic sadface: Username and password do not match any user in this service"),
        ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
        ("","secret_sauce","Epic sadface: Username is required"),
        ("standard_user","","Epic sadface: Password is required")
    ],
    ids=["user_pass_dont_match","locked_out_user","empty_username","empty_password"]
) 
def test_invalid_login(page: Page,user,password,error_msg):
    login_page = LoginPage(page=page)
    login_page.goto()
    login_page.login(user,password)
    expect(login_page.error).to_have_text(error_msg)
    expect(login_page.login_button).to_be_visible()