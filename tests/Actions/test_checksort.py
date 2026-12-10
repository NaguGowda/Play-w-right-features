import pytest
from playwright.sync_api import Page

@pytest.mark.sanity
def test_checksor(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # ddd = page.locator("#colors>options")
    dd = page.get_by_label("Sorted List:")

    testd = [i.split() for i in dd.all_text_contents()]
    original = testd.copy()
    ssorted = sorted(original)
    print("original:",original)
    print("ssorted:",ssorted)
    for ss in ssorted:
        print(ss)

    if original == ssorted:
        print("all tests passed sorted")
    else:
        print("not all tests sorted")

    page.wait_for_timeout(5000)