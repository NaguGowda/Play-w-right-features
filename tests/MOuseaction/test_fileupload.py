from playwright.sync_api import Page, expect


def test_fileupload(page:Page):
    file_p = "FileUploads/test1.txt"
    page.goto("https://testautomationpractice.blogspot.com/")
    page.locator("#singleFileInput").set_input_files(file_p)
    page.locator("//button[.='Upload Single File']").click()
    page.wait_for_timeout(5000)

    expect(page.locator("#singleFileStatus")).to_contain_text("Single file selected:")
    print("Single file uploaded / selected:")
    page.wait_for_timeout(5000)

def test_fileupload(page:Page):
    file_p = ["FileUploads/test1.txt", "FileUploads/test2.txt"]
    page.goto("https://testautomationpractice.blogspot.com/")
    page.locator("#multipleFilesInput").set_input_files(file_p)
    page.locator("//button[.='Upload Multiple Files']").click()
    page.wait_for_timeout(5000)

    expect(page.locator("#multipleFilesStatus")).to_contain_text("Multiple files selected:")
    print("More file uploaded / selected:")
    page.wait_for_timeout(5000)
