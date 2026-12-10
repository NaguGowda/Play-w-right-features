import pytest
from playwright.sync_api import Page

@pytest.Mark.sanity
def test_lunach(page:Page):
    page.goto('https://www.google.com')
    page.wait_for_timeout(5000)

    page.locator(".pPBA3c").click()
    page.wait_for_timeout(5000)