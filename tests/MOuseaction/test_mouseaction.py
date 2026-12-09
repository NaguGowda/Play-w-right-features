import pytest
from playwright.sync_api import Page, expect

@pytest.mark.skip
def test_mouseover(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(5000)

    point1 = page.locator(".dropbtn")
    point1.hover()

    lap = page.locator(".dropdown-content a:nth-child(2)")
    lap.hover()

    page.wait_for_timeout(5000)


@pytest.mark.skip
def test_rightclick(page:Page):
    page.goto("https://swisnl.github.io/jQuery-contextMenu/demo.html")
    rt = page.locator(".context-menu-one")
    rt.click(button="right")  #right, left, middle

    page.wait_for_timeout(5000)

@pytest.mark.skip
def test_doubleclick(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(5000)

    btnn = page.locator("//button[@ondblclick='myFunction1()']")
    btnn.dblclick()

    f1 = page.locator("#field1")
    f2 = page.locator("#field2")
    expect(f2).to_have_value("Hello World!")

    page.wait_for_timeout(5000)



def test_doubleclick(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(5000)

    src = page.locator("#draggable")
    target = page.locator("#draggable")

    # Method 01
    # src.hover()
    # page.mouse.down()
    # page.wait_for_timeout(5000)
    # target.hover()
    # page.mouse.up()

    # Method 02
    src.drag_to(target)
    page.wait_for_timeout(5000)