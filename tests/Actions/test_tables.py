import pytest
from playwright.sync_api import Page, expect

@pytest.mark.sanity
def test_tabless(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    tb = page.locator("table[name='BookTable'] tbody")
    expect(tb).to_be_visible()

    rows = tb.locator("tr")
    page.wait_for_timeout(9000)
    expect(rows).to_have_count(7)
    rowc = rows.count()
    print("row count:",rowc)
    page.wait_for_timeout(9000)


    cols = tb.locator("th")
    expect(cols).to_have_count(4)

    colc = cols.count()
    print("col count:",colc)

    rowd = rows.nth(2).locator("td")
    print("2 nd row data:",rowd.all_inner_texts())

    expect(rowd).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])

    alldata= rows.all()
    for i in alldata[1:]:
        alldata = i.locator("td").all_inner_texts()
        print("row data:",alldata)

    alldata = rows.all()
    page.wait_for_timeout(9000)

    for cc in alldata[1:]:
        authname = cc.locator("td").nth(1).inner_text()
        print("row data:", authname)

        if authname == "Mukesh":
            authbook = cc.locator("td").nth(0).inner_text()
            print(f"the {authname} and {authbook:}")
    page.wait_for_timeout(5000)
