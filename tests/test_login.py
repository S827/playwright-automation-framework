from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        login = LoginPage(page)
        login.open_login_page()
        login.login("standard_user", "secret_sauce")
        assert "inventory" in page.url
        login.add_first_product_to_cart()
        assert page.locator(".shopping_cart_badge").inner_text()=='1'
        login.go_to_cart()
        assert page.locator(".inventory_item_name").inner_text() == "Sauce Labs Backpack"
        login.click_checkout()
        login.fill_checkout_info(
            first_name="Div",
            last_name="test",
            zip_code='12345'
            )
        assert "checkout-step-two" in page.url
        login.click_finish()
        assert page.locator(".complete-header").inner_text() == 'Thank you for your order!'
        browser.close()