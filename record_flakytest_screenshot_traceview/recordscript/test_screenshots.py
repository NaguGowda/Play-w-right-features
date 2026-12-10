# import time
import datetime

import pytest
from patchright.async_api import Playwright
from patchright.sync_api import expect

@pytest.mark.sanity
def test_screenshotss(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False, args=['--start--maximize'])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://demowebshop.tricentis.com/")
    # timer = str(int(time.time()))
    datetimee = datetime.datetime.now().strftime("%Y-%m-%d-%H-%M-%S")

    # partial screenshot
    # page.screenshot(path=f"Screenshots/screenshot_{datetimee}.png")

    # full screenshot
    # page.screenshot(path=f"Screenshots/screenshot_{datetimee}.png", full_page=True)


    # entire / element specific screenshot
    # img = page.locator("//div[@class ='page home-page']")
    # img.screenshot(path=f"Screenshots/screenshot_{datetimee}.png")

    #element specific
    imm = page.locator("img[title='Show details for $25 Virtual Gift Card']")
    imm.screenshot(path=f"Screenshots/screenshot_{datetimee}.png")