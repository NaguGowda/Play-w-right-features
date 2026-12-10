import pytest
from playwright.sync_api import Page

@pytest.mark.sanity
def test_lunach(page:Page):
    page.goto("https://uat-digitalfactory.heromotocorp.com/login")
    page.wait_for_timeout(10000)

    page.get_by_label("Login ID").fill("Admin")
    page.wait_for_timeout(5000)