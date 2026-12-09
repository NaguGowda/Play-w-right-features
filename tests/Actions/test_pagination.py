from playwright.sync_api import Page


def test_pagin(page:Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")
    page.wait_for_timeout(5000)

    has_page = True
    while has_page:
        rowss = page.locator("#example tbody tr").all()
        for row in rowss:
            print(row.inner_text())
        page.wait_for_timeout(5000)

        next_but =page.locator("//button[@aria-label='Last']")
        isdisable = next_but.get_attribute("class")
        if "disabled" in isdisable:
            has_page = False
        else:
            next_but.click()




