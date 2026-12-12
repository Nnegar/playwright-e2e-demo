from pages.cart_page import CartPage
from playwright.sync_api import Page, expect
from pages.checkout_page import CheckoutPage
import pytest


def test_full_checkout(inventory_page, page: Page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.add_to_cart("sauce-labs-bike-light")
    inventory_page.open_cart()
    cart_page = CartPage(page)
    cart_page.checkout()
    checkout_page = CheckoutPage(page)
    checkout_page.fill_info("negar","najafi","12345")
    checkout_page.continue_()
    expect(checkout_page.subtotal_label).to_be_visible()
    expect (checkout_page.item_prices).to_have_count(2)
    item_prices_list = checkout_page.get_item_prices()
    assert sorted(item_prices_list) == sorted([29.99, 9.99])
    subtotal = checkout_page.get_amount(checkout_page.subtotal_label)
    assert round(sum(item_prices_list),2) == subtotal
    tax_amount = checkout_page.get_amount(checkout_page.tax)
    assert  tax_amount == 3.2
    total = checkout_page.get_amount(checkout_page.total)
    assert total == round(tax_amount+subtotal,2)
    checkout_page.finish()
    expect(checkout_page.thank_you).to_have_text("Thank you for your order!")
    
@pytest.mark.parametrize(
    "fields, expected_error",
    [
     (["","najafi","12345"],"Error: First Name is required"),
     (["neg","","1234"], "Error: Last Name is required"),
     (["neg","najafi",""], "Error: Postal Code is required")
      ],
    ids=["firstname_empty","lastname_empty","postal_empty"]
)  
def test_missing_checkout_fields(inventory_page, page: Page, fields, expected_error):
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.open_cart()
    cart_page = CartPage(page)
    cart_page.checkout()
    checkout_page = CheckoutPage(page)
    checkout_page.fill_info(*fields)
    checkout_page.continue_()
    expect(checkout_page.error).to_have_text(expected_error)
    
    