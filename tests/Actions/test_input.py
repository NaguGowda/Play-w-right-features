# from patchright.async_api import Page, expect
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.sanity
def test_inn(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    text_box = page.locator("#name")

    expect(text_box).to_be_visible()
    # expect(text_box).to_be_editable(timeout=5)
    # expect(text_box).to_be_clickable()
    expect(text_box).to_be_enabled()
    expect(text_box).to_have_attribute("maxlength","15")

    maxle = text_box.get_attribute("maxlength")
    print("max len of attrbute :  ",maxle)


    text_box.fill("hello world")
    takeinp = text_box.input_value()
    print("input value is: ",takeinp)
    page.wait_for_timeout(5000)
