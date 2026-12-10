import pytest
from playwright.sync_api import Page, expect

# def select_checkin(page,year, month, day):


@pytest.Mark.sanity
def test_caleboostrap(page:Page):
    page.goto("https://www.booking.com/")
    opo =page.locator("//button[@aria-label='Dismiss sign-in info.']").click()
    page.wait_for_timeout(5000)

    page.get_by_test_id("searchbox-dates-container").click()

    # select_checkin(page,"2025","October", "10")
    # select_checkout(page,"2026","October", "10")

    checking = page.locator("span[data-testid$='date-display-field-start']").inner_text()
    checkout = page.locator("span[data-testid$='date-display-field-end']").inner_text()

    print("checking date is ",checking)
    print("checkout date is ",checkout)

    expect(page.locator("span[data-testid$='date-display-field-start']")).to_contain_text(checking)
    expect(page.locator("span[data-testid$='date-display-field-end']")).to_contain_text(checkout)
