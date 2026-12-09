import pytest
from playwright.sync_api import Page, sync_playwright, expect

# @pytest.fixture(scope="session")
def test_xpath(page: Page):
    page.goto("https://demowebshop.tricentis.com/")
    page.wait_for_timeout(1000)

    page.locator("xpath=//ul[@class='top-menu']//a[@href='/apparel-shoes']").click()
    page.wait_for_timeout(5000)

    pc = page.locator("//h2//a[starts-with(@href,'/blue')]")
    pc.count()
    expect(pc).to_have_count(pc.count())
    page.wait_for_timeout(5000)
    # page.locator("")

    anews = page.locator("//strong[text()='Newsletter']")
    expect(anews).to_be_visible()
    page.wait_for_timeout(5000)

    pagegoogle = page.locator("//div[@class='column follow-us']//li[last()]")
    expect(pagegoogle).to_have_text("Google+")
    page.wait_for_timeout(5000)

    pagegoogle = page.locator("//div[@class='column follow-us']//li[position()=2]")
    expect(pagegoogle).to_have_text("Twitter")
    page.wait_for_timeout(5000)