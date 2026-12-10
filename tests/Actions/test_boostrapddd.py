import pytest
from playwright.sync_api import Page, expect

@pytest.Mark.sanity
def test_boostrapd(page:Page):

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()

    page.get_by_role("link", name="PIM").click()
    page.wait_for_timeout(3000)

    page.locator("form i").nth(2).click()
    page.wait_for_timeout(4000)

    allop = page.locator("//div[@role='listbox']//span")
    testd = [i.split() for i in allop.all_text_contents()]
    for ss in testd:
        print(ss)

    page.wait_for_timeout(3000)
    count = allop.count()
    print("total count is : ",count)

    expect(allop).to_have_count(count)

    for i in range(count):
        allop.nth(i).text_content()

    for i in range(count):
        text = allop.nth(i).inner_text()
        if text == "IT Manager":
            allop.nth(i).click()
            break

    page.wait_for_timeout(3000)
