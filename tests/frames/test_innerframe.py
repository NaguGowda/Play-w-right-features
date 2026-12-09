import pytest
from playwright.sync_api import Page, expect

@pytest.mark.skip(reason="skip")
def test_framess(page:Page):
    page.goto("https://ui.vision/demo/webtest/frames/")

    frames = page.frames
    print("Total count of frames are  ",len(frames))
    page.wait_for_timeout(5000)
    # frame1 = page.frame_locator("//frame[@src='frame_1.html']")
    # or
    frame3 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_3")

    page.wait_for_timeout(5000)


# def test_iframe(page:Page):
#     page.goto("https://ui.vision/demo/webtest/frames/")
#     frame3 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_3")
#     frame3.locator("//input[@name='mytext3']").fill("Hello Dear Lavu")
#     childf = frame3.child_frames
#     print("Total count of child frames are ===> ",len(childf))
#
#     abab = childf[0]
#     rd = abab.get_by_label("I am a human")
#     page.wait_for_timeout(5000)
#     rd.check()
#     page.wait_for_timeout(5000)
#     expect(rd).to_be_checked()
#
#     page.wait_for_timeout(5000)
#
#
# from playwright.sync_api import Page, expect
#

def test_iframe(page: Page):
    page.goto("https://ui.vision/demo/webtest/frames/")

    # Use frame_locator (recommended over page.frame)
    frame3 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_3")
    frame3.locator("input[name='mytext3']").fill("Hello Dear Lavu")

    childf = frame3.child_frames
    print("Total count of child frames are ===> ",len(childf))

    # Locate by role="radio" and click with force=True to bypass frame_5 overlap
    abab = childf[0]
    rd = abab.get_by_role("radio", name="I am a human")
    rd.click()
    # Verify aria-checked="true"
    expect(rd).to_be_checked()
