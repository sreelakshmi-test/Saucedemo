from playwright.sync_api import sync_playwright
import time

def test_checkout():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=800)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        page.click("text=Add to cart")
        page.click(".shopping_cart_link")
        page.click("#checkout")

        page.fill("#first-name", "QA")
        page.fill("#last-name", "Tester")
        page.fill("#postal-code", "123456")
        page.click("#continue")
        page.click("#finish")

        page.locator(".complete-header").wait_for()
        assert page.locator(".complete-header").inner_text() == "Thank you for your order!"

        time.sleep(5)
        browser.close()
