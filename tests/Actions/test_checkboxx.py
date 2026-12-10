# from patchright.async_api import Page, expect
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.sanity
def test_inn(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    days = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
    print("all the days are  : ",len(days))
    checkboxxx=[]

    checkboxxx = [page.get_by_label(day) for day in days]
    # print("checkboxxx is :",checkboxxx)
    print("len(checkboxxx) is :",len(checkboxxx))

    for dacheckbb in checkboxxx:
        dacheckbb.check()
        expect(dacheckbb).to_be_checked()
    page.wait_for_timeout(5000)

    for dacheckbb in checkboxxx[-2:]:
        dacheckbb.uncheck()
        expect(dacheckbb).not_to_be_checked()
        
    page.wait_for_timeout(5000)