from playwright.sync_api import sync_playwright


def test_add_to_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)

        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        page.click("text=Add to cart")
        page.click(".shopping_cart_link")

        assert page.is_visible(".cart_item")
        browser.close()
