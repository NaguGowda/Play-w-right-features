import pytest
from playwright.sync_api import sync_playwright, expect


# Method 1: Defines and launches the browser, then yields the page
@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False,args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

        yield page  # Passes the open page to the test method

        page.wait_for_timeout(2000)
        browser.close()


# Method 2: Uses the open page to perform test operations
def test_operations(page):
    expect(page).to_have_title("Google")

    # Example operation: type into the search bar
    search_box = page.locator("textarea[name='q']")
    search_box.fill("Playwright Python")
    search_box.press("Enter")

    page.wait_for_timeout(2000)
