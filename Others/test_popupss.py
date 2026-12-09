import pytest
from patchright.sync_api import expect
from playwright.sync_api import Page, Playwright

@pytest.mark.skip(reason="Need to be implemented")
def test_browsepopup(page:Page):
    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(page.locator("text=Congratulations")).to_be_visible()
    page.wait_for_timeout(5000)

def test_context(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(http_credentials={"username":"admin", "password":"admin"})
    page = context.new_page()

    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(page.locator("text =Congratulations")).to_be_visible()
    page.wait_for_timeout(5000)