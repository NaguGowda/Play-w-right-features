import pytest
from playwright.sync_api import Page, expect

@pytest.mark.sanity
def test_cal(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # 1
    # cal = page.locator("#datepicker")
    # expect(cal).to_be_visible()
    # cal.fill("12/09/2026")
    page.wait_for_timeout(5000)

    # 2
    cale = page.locator("#txtDate").click()
    # mn = cale.locator(".ui-datepicker-month").click()
    # expect(mn).to_be_visible()
    page.wait_for_timeout(5000)

