import pytest
from pages.inventory_page import InventoryPage
from playwright.sync_api import Page
from pages.login_page import LoginPage


@pytest.fixture
def standard_user():
    return "standard_user"


@pytest.fixture
def password():
    return "secret_sauce"

@pytest.fixture
def inventory_page(page: Page, standard_user, password):
    login_page=LoginPage(page)
    login_page.goto()
    login_page.login(standard_user, password)
    return InventoryPage(page)
    
    