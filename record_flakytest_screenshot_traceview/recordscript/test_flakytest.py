from multiprocessing import context

import pytest
from playwright.sync_api import Page

@pytest.Mark.sanity
def test_flaky(page:Page):
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.wait_for_timeout(10000)
    page.locator("//button[@type='submit']").click()
    page.wait_for_timeout(5000)
    cv = page.locator("//span[contains(.,'Leave')]")
    # expect(cv).to_have_text("Leave")
    cv.click()
    page.wait_for_timeout(5000)