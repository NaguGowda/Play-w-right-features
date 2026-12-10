from ast import main

import pytest
from playwright.sync_api import sync_playwright, expect
from browser_manager import BrowserLauncher  # Importing your OOP class

@pytest.mark.sanity
def test_locators():
    url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    browsers_to_test = ["chromium"] #"firefox", "webkit"

    with (sync_playwright() as p):
        for browser_name in browsers_to_test:
            launcher = BrowserLauncher(playwright=p, browser_name=browser_name, headless=False)
            try:
                page = launcher.launch_maximized()
                launcher.open_url(url)

                # Pause briefly so you can visually verify the maximized window
                page.wait_for_timeout(10000)

                expect(page.get_by_text("© 2005 - 2026 ")).to_be_visible()

                page.get_by_placeholder("Username").fill("Admin")
                page.get_by_placeholder("Password").fill("admin123")

                Logclick = page.get_by_role("button",name=" Login ")
                Logclick.click()


                landed = page.get_by_text("OrangeHRM OS 5.9")
                expect(landed).to_be_visible()
                page.wait_for_timeout(10000)

                page.get_by_test_id("data-v-6475d26d").click()
                page.wait_for_timeout()
                expect(page.get_by_text("Employee Distribution by Location")).to_be_visible()

                page.get_by_role("button",name="  Add  ").click()
                page.wait_for_timeout(10000)


            finally:
                launcher.close()


if __name__ == "__main__":
    main()
