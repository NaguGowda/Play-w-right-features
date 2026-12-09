
from playwright.sync_api import Page, sync_playwright, expect

# def test_xpath(page: Page):
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=True,)
#         context = browser.new_context(no_viewport=False)
#         page = context.new_page()
#
#         page.goto("https://demo.nopcommerce.com/")
#         page.wait_for_timeout(10000)

def test_xpath(page: Page):
    page.goto("https://demowebshop.tricentis.com/")
    page.wait_for_timeout(10000)
    # page.locator("xpath=//your_xpath_here")
    # absolute
    alert = page.locator("//html/body/div[4]/div[1]/div[4]/div[3]/div/div/div[3]/div[7]/div/div[1]/a/img")
    expect(alert).to_be_visible()
    page.wait_for_timeout(5000)

# relative_path
    page.locator("//a[@class='ico-register']").click()
    page.wait_for_timeout(5000)
    page.go_back()
    page.wait_for_timeout(5000)

    search = page.locator("//input[@value='Search store']").fill("Search all store")
    page.wait_for_timeout(5000)

    product = page.locator("//h2//a[contains(@href,'computer')]")
    count = product.count()
    print("product count is:",count)

    expect(product).to_have_count(count)

    print("first product",product.first.text_content())
    print("last product",product.last.text_content())
    print("nth product",product.nth(2).text_content())

    """All products"""
    name = product.all_text_contents()
    print("all product name:",name)

    for i in name:
        print("product name:",i)

    page.wait_for_timeout(5000)
    # if count < 4:
    #     print("product count is < 4")
    # else:
    #     print("product count is > 4")


    page.locator("//a[contains(@xpath,'1')]").click()
    page.wait_for_timeout(5000)

    # page.locator("")