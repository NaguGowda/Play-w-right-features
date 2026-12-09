# https://testautomationpractice.blogspot.com/p/playwrightpractice.html

from playwright.sync_api import expect, sync_playwright


def test_locat():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

        # Your locator assertions here

        browser.close()
