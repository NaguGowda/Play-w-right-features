import pytest
from patchright.async_api import Page
from playwright.sync_api import expect

@pytest.Mark.sanity
def test_flaky(page:Page):
    page.goto("https://www.demoblaze.com/")
    expect(page).to_have_url("https://www.demoblaze.com/")
    page.wait_for_timeout(3000)

def test_flaky2(page:Page):
    page.goto("https://www.demoblaze.com/")
    expect(page).to_have_url("https://www.demoblaze.com1/")
    page.wait_for_timeout(3000)

def test_flaky3(page:Page):
    page.goto("https://www.demoblaze.com/")
    page.wait_for_timeout(3000)
    page.locator("#login2").click()
    page.locator("#loginusername").fill("admin")
    page.wait_for_timeout(5000)
    page.locator("#loginpassword").fill("admin")
    page.wait_for_timeout(5000)
    page.locator("button:has-text('Log in')").click()
    page.wait_for_timeout(3000)