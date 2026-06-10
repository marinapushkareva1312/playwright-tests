from playwright.sync_api import sync_playwright
import pytest

def test_homepage_loads():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://www.demoblaze.com")
        assert "STORE" in page.title()
        print("✓ Homepage loaded successfully")
        browser.close()

def test_login_with_valid_credentials():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://www.demoblaze.com")
        page.click("#login2")
        page.wait_for_selector("#loginusername")
        page.fill("#loginusername", "testuser123")
        page.fill("#loginpassword", "testpass123")
        page.click("button:has-text('Log in')")
        page.wait_for_timeout(2000)
        print("✓ Login test completed")
        browser.close()

def test_product_page_loads():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://www.demoblaze.com")
        page.click("text=Samsung galaxy s6")
        page.wait_for_timeout(2000)
        assert page.is_visible("text=Add to cart")
        print("✓ Product page loaded with Add to cart button")
        browser.close()

if __name__ == "__main__":
    test_homepage_loads()
    test_login_with_valid_credentials()
    test_product_page_loads()
    print("\nAll Playwright tests passed! ✓")