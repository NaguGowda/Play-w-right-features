from playwright.sync_api import Page, expect


def test_framess(page:Page):
    page.goto("https://ui.vision/demo/webtest/frames/")

    frames = page.frames
    print("Total count of frames are  ",len(frames))
    page.wait_for_timeout(5000)
    # frame1 = page.frame_locator("//frame[@src='frame_1.html']")
    # or
    frame1 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_1")

    textbox = frame1.locator("//input[@name='mytext1']")
    textbox.fill("Hello Dear")

    expect(textbox).to_have_value("Hello Dear")
    page.wait_for_timeout(5000)
