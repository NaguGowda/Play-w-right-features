from idlelib import browser

import pytest
from patchright.sync_api import Playwright
from playwright.sync_api import Page, expect
from idlelib import browser

from playwright.sync_api import sync_playwright, Page

@pytest.Mark.sanity
def test_gemini(page:Page):
    # with sync_playwright() as p:
    # browser = p.chromium.launch(headless=True)
    # page = browser.new_page()

    page.goto("https://testautomationpractice.blogspot.com/")

    # 1    . Click the input field to open the calendar popup
    # Adjust the locator if needed (e.g., targeting the second input box)
    date_input = page.locator("#txtDate")
    date_input.click()
    page.wait_for_timeout(5000)

    month_dropdown = page.locator(".ui-datepicker-month")
    month_dropdown.select_option(label="Jan")
    page.wait_for_timeout(5000)
        # 2. Select the Year from the year dropdown
        # Note: Always select Year first, as changing the year can reset the month dropdown
    year_dropdown = page.locator(".ui-datepicker-year")
    year_dropdown.select_option(label="2023")
    page.wait_for_timeout(5000)



        # 4. Click the specific Day
        # Using exact=True ensures "1" doesn't accidentally match "10", "11", "21", etc.
    day_cell = page.locator(".ui-datepicker-calendar tbody tr td").get_by_text("20")
    day_cell.click()

    page.wait_for_timeout(5000)


def test_popwindow(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()

    page.goto("https://testautomationpractice.blogspot.com/")

    # def handle_pop(popup):
    #     popup.wait_for_load_state()
    # page.on("load", handle_pop)

    page.on("popup", lambda popup: popup.wait_for_load_state())

    page.locator("#PopUp").click()
    page.locator("#PopUp").click()
    page.wait_for_timeout(5000)

    all_page = context.pages
    print("TOtal popup context pages open",len(all_page))

    for pw in all_page:
        print("all pages url is :", pw.url)
        title = pw.title()
        print("title is ",title)
        if "Playwright" in title:
            pw.locator(".getStarted_Sjon").click()
            expect(pw).to_have_title("Installation | Playwright")
            pw.close()




