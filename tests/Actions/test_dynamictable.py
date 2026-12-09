from playwright.sync_api import Page, expect


def test_dynamtable(page:Page):
    # page.goto("https://practice.expandtesting.com/")
    page.goto("https://practice.expandtesting.com/dynamic-table")
    page.wait_for_timeout(5000)

    tble = page.locator("div table.table tbody")

    tabler = tble.locator("tr").all()
    # for ii,rr in enumerate(tabler):
    #     cell = rr.locator("th, td").all_inner_texts()
    #     if cell[3] == "Chrome":
    #         print("all row data is :",rr[3])
    #         break

    for row in tabler:
        rowdata = row.locator("td").nth(0).inner_text()
        print("all inner dat of rows is :",rowdata)
        if rowdata == "Chrome":
            cpu_load = row.locator("td:has-text('%')").inner_text()
            print("cpu load is ",cpu_load)
            break

    expect(page.locator("#chrome-cpu")).to_contain_text(cpu_load)

    page.wait_for_timeout(5000)