from playwright.sync_api import Page


def test_keyboea(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(5000)

    text1 = page.locator("input[name$='input1']")  #.fill("hello How are you")
    text1.focus()
    page.keyboard.insert_text("Hello World")
    page.wait_for_timeout(5000)

    page.keyboard.press("Control+A")
    page.keyboard.press("Control+C")
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")

    text2 = page.locator("input[name$='input2']")
    text2.focus()
    page.keyboard.press("Control+V")
    text3 = page.locator("input[name$='input3']")
    text3.focus()
    page.keyboard.press("Control+V")
    page.wait_for_timeout(5000)

