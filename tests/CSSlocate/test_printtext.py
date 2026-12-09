from playwright.sync_api import Page

def test_method(page: Page):
    # 1. Navigate to your target URL
    page.goto("https://demowebshop.tricentis.com/")

    # 2. Define the locator
    links = page.locator('h2 > a[href*="comput"]')

    # 3. Wait for the elements to load
    links.first.wait_for()

    # 4. Print text and href for all 4 matches
    for link in links.all():
        print(f"Text: {link.inner_text()} | URL: {link.get_attribute('href')}")
