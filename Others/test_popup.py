from idlelib import browser

from patchright.sync_api import Playwright
from playwright.sync_api import Page, expect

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




