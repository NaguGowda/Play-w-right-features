from multiprocessing import context

import pytest
from patchright.async_api import Playwright
from patchright.sync_api import expect

@pytest.Mark.sanity
def test_record_all(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(
        record_video_dir = 'video/',
        # record_audio_dir = 'audio/',
        record_video_size = {'width':1024,'height':768},
        # record_audio_rate = {'rate':44100},
    )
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
