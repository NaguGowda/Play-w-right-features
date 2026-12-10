# from patchright.async_api import Page, expect
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.sanity
def test_inn(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    radiobtn = page.locator("//input[@id='male']")
    radiobtnf = page.locator("//input[@id='female']")

    expect(radiobtn).to_be_visible()
    expect(radiobtn).to_be_enabled()

    radiobtn.click()
    page.wait_for_timeout(1000)

    expect(radiobtnf).not_to_be_checked()

    page.wait_for_timeout(1000)

    # checkS = page.locator("//input[@type='checkbox' and @id='sunday']")
    # checkS.check()
    # expect(checkS).to_be_visible()
    # expect(checkS).to_be_checked()
    # page.wait_for_timeout(5000)

    days = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
    print("all the days are  : ",len(days))

    # checkd = page.get_by_label("Days")
    # page.wait_for_timeout(1000)

    for day in days:
        expc = page.check(day)
        expect(expc).to_be_checked()
        page.wait_for_timeout(5000)