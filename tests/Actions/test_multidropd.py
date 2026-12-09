from playwright.sync_api import Page, expect


def test_multiledropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # page.locator("#colors").select_option(["Blue","Yellow","White"])
    # page.locator("#colors").select_option(label=["Blue","Yellow","White"])
    # drop = page.locator("#colors").select_option(value=["Blue","Yellow","White"])
    drop = page.locator("#colors").select_option(index=[4,4,3])
    # expect(drop).to_be_visible()
    print("The dropdown is :",drop)
    page.wait_for_timeout(5000)
