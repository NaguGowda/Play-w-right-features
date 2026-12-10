import pytest
from playwright.sync_api import Playwright

@pytest.Mark.sanity
def test_context(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(http_credentials={"username":"admin", "password":"admin"})
    page = context.new_page()

    #open context of browser luanch
    #then
