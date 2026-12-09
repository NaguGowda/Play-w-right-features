from playwright.sync_api import Page, expect


def test_singledropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # drop = page.locator("#country").select_option(label="india")
    # drop = page.locator("#country").select_option("india")
    # drop = page.locator("#country").select_option(value="india")
    drop = page.locator("#country").select_option(index=4)
    # expect(drop).to_be_visible()

    page.wait_for_timeout(2000)
    ddowns = page.locator("#country>option")
    expect(ddowns).to_have_count(10)

    dropd = [dd.strip() for dd in ddowns.all_text_contents()]
    print(dropd)

    for i in dropd:
        print(i)

    page.wait_for_timeout(5000)