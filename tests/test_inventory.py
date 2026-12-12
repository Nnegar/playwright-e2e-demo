from playwright.sync_api import Page, expect
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import pytest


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
    
def test_sort_by_price_low_to_high(inventory_page):
    inventory_page.sort_by_price_low_to_high()
    expect(inventory_page.prices).to_have_count(6)
    prices = inventory_page.get_prices()
    assert len(prices) == 6
    assert prices == sorted(prices)
    
def test_cart_contents(inventory_page, page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.add_to_cart("sauce-labs-bike-light")
    inventory_page.open_cart()
    cart_page = CartPage(page)
    expect(cart_page.item_names).to_have_count(2)
    item_names = cart_page.get_item_names()
    assert sorted(item_names) == sorted(["Sauce Labs Backpack","Sauce Labs Bike Light"])

@pytest.mark.xfail(
                   reason="Price sorting does not work for problem_user",
                   strict=True,
                   raises=AssertionError
                   )
def test_problem_user_price_sorting(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("problem_user","secret_sauce")
    inventory_page = InventoryPage(page)
    inventory_page.sort_by_price_low_to_high()
    expect(inventory_page.prices).to_have_count(6)
    prices = inventory_page.get_prices()
    assert prices == sorted(prices)