import os

import pytest
# https://testautomationpractice.blogspot.com/p/download-files_25.html
from playwright.sync_api import Page, expect

@pytest.mark.sanity
def test_fileupload(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")
    page.locator("#inputText").fill("Hello Im here dude")
    page.wait_for_timeout(5000)

    page.locator("#generateTxt").click()
    page.wait_for_timeout(5000)
    page.on("download", lambda download:download.save_as("download/test.txt"))
    page.wait_for_timeout(5000)
    page.locator("#txtDownloadLink").click()
    # def handle_download(download):
    #     download.save_as("download/test.txt")
    #
    # page.on("download", handle_download)
    # or
    # page.locator("generatePdf").click()

    page.wait_for_timeout(5000)

    if os.path.exists("download/test.txt"):
        print("file exists")
    else:
        print("file does not exist")
