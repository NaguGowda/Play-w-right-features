import pytest
from playwright.sync_api import Page, expect

@pytest.mark.skip
def test_cal(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    # page.goto("https://demoqa.com/alerts")
    def handle_dai(dailog):
        dailog.accept()

    page.on("dialog",handle_dai)
    # page.locator("#alertButton").click()
    page.wait_for_timeout(3000)
    page.locator("#alertBtn").click()
    page.wait_for_timeout(5000)

@pytest.mark.skip
def test_cal2(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    # page.goto("https://demoqa.com/alerts")
    # def handle_dai(dailog):
    #     dailog.accept()

    page.on("dialog",lambda dailog:dailog.accept())
    # page.locator("#alertButton").click()
    page.wait_for_timeout(3000)
    page.locator("#alertBtn").click()
    page.wait_for_timeout(5000)

@pytest.mark.skip
def test_confirmdailog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    # page.goto("https://demoqa.com/alerts")
    # def handle_dai(dailog):
    #     dailog.accept()

    # page.on("dialog",lambda dailog:dailog.accept())
    page.on("dialog",lambda dailog:dailog.dismiss())
    # page.locator("#alertButton").click()
    page.wait_for_timeout(3000)
    page.locator("#confirmBtn").click()
    page.wait_for_timeout(5000)

    text = page.locator("#demo").inner_text()
    print(text)
    expect(page.locator("#demo")).to_have_text("You pressed Cancel!")

@pytest.mark.sanity
def test_confirmdailog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.on("dialog", lambda dailog: dailog.accept("LavuNagu"))
    # page.locator("#alertButton").click()
    page.wait_for_timeout(3000)
    page.locator("#promptBtn").click()
    page.wait_for_timeout(3000)
    cancel = page.locator("#demo").inner_text()
    print(cancel," canceled")
    expect(page.locator("#demo")).to_have_text("Hello LavuNagu! How are you today?")
