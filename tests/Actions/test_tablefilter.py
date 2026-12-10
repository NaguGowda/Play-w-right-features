import pytest
from playwright.sync_api import Page, expect

@pytest.mark.sanity
# @pytest.mark.skip(reason="skip")
def test_pagin(page:Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")
    page.wait_for_timeout(5000)

    ddown = page.locator("#dt-length-0") # filter option
    ddown.select_option(label="25")

    rowss = page.locator("#example tbody tr") #rows
    expect(rowss).to_have_count(25)