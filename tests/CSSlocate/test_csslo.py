# https://demowebshop.tricentis.com/
# from pydoc import browser

import chromium
import pytest
from playwright._impl import browser
from playwright.sync_api import Page

@pytest.Mark.sanity
def test_css(page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    title = page.get_by_title("Tricentis Demo Web Shop")
    print(title)
    page.wait_for_timeout(9000)

    page.locator("#small-searchterms").fill("Tricentis Demo Web Shop")
    page.wait_for_timeout(3000)

    page.locator("input[value = 'Search']").click()
    page.wait_for_timeout(9000)
    # input[value = 'Search']