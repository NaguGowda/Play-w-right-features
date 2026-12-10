from multiprocessing import context

import pytest
from patchright.async_api import Playwright
from patchright.sync_api import expect

@pytest.mark.sanity
def test_record_all(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(no_viewport=True)
    #start tracing
    context.tracing.start(screenshots=True, snapshots=True)

    page = context.new_page()

    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.locator("//button[@type='submit']").click()
    page.wait_for_timeout(5000)
    cv = page.locator("//span[contains(.,'Leave')]")
    # expect(cv).to_have_text("Leave")
    cv.click()
    page.wait_for_timeout(5000)

    #closing trace
    context.tracing.stop(path="trace.zip")

    context.close()
    # context.browser.quit()
    browser.close()