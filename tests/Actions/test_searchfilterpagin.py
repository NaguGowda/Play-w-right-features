from playwright.sync_api import Page, expect

def test_pagin(page:Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")
    page.wait_for_timeout(5000)

    ddown = page.locator("#dt-length-0") # filter option
    ddown.select_option(label="25")

    rowss = page.locator("#example tbody tr") #rows
    expect(rowss).to_have_count(25)

    search_input = page.locator("#dt-search-0")
    search_input.fill("san")
    page.wait_for_timeout(5000)  # Short wait for table filtering to settle

    has_page = True
    while has_page:
        rowss = page.locator("#example tbody tr").all()
        for row in rowss:
            print(row.inner_text())
        page.wait_for_timeout(5000)

        next_but = page.locator("//button[@aria-label='Last']")
        isdisable = next_but.get_attribute("class")
        if "disabled" in isdisable:
            has_page = False
        else:
            next_but.click()
