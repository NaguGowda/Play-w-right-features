import re
from playwright.sync_api import sync_playwright, expect


def test_launch_webpage():
    with sync_playwright() as p:
        # Launch visible Chromium browser
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        # Navigate to the webpage
        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

        # Verify the page title contains "Google"
        expect(page).to_have_title("Automation Testing Practice: PlaywrightPractice")
        sele = page.get_by_role("checkbox", name=" Accept terms").click()
        page.wait_for_timeout(5000)

        # page.get_by_text("important")
        # row = page.locator("link").filter(has_text="List item 2 with : link")
        # row.get_by_text("link", exact=True).click()
        page.get_by_text("Submit Form").click()


        page.get_by_label("Email Address:").fill("okok")
        page.get_by_label(" Standard").click()


        page.get_by_placeholder("Phone number (xxx-xxx-xxxx)").fill("89878654345")

        page.get_by_alt_text("logo image").click()
        page.wait_for_timeout(5000)

        page.get_by_title("Home").click()
        page.wait_for_timeout(5000)

        page.get_by_test_id("edit-profile-btn").click()
        page.wait_for_timeout(5000)

        page.get_by_test_id("footer-button").click()

        # Pause briefly so you can see the window
        page.wait_for_timeout(5000)

        # Clean up
        browser.close()
