from playwright._impl.isomorphic import time
from playwright.sync_api import Page


def test_dynamo(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(1000)

    for i in range(6):
        dyna = page.locator("//button[@class='start' or @class='stop']")
        dyna.click()
        page.wait_for_timeout(5000)
        print("clicking")