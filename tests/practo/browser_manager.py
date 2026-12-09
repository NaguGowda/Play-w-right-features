from playwright.sync_api import sync_playwright, Playwright, Browser, BrowserContext, Page


class BrowserLauncher:
    def __init__(self, playwright: Playwright, browser_name: str = "chromium", headless: bool = False):
        self.playwright = playwright
        self.browser_name = browser_name.lower()
        self.headless = headless
        self.browser: Browser | None = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    def launch_maximized(self) -> Page:
        """Launches the chosen browser and maximizes its window/viewport."""
        if self.browser_name == "chromium":
            print(f"[{self.browser_name.upper()}] Launching Chromium...")
            self.browser = self.playwright.chromium.launch(
                headless=self.headless,
                args=["--start-maximized"]
            )
            self.context = self.browser.new_context(no_viewport=True)

        # elif self.browser_name == "firefox":
        #     self.browser = self.playwright.firefox.launch(headless=self.headless)
        #     self.context = self.browser.new_context(
        #         viewport={"width": 1920, "height": 1080}
        #     )
        #
        # elif self.browser_name == "webkit":
        #     self.browser = self.playwright.webkit.launch(headless=self.headless)
        #     self.context = self.browser.new_context(
        #         viewport={"width": 1920, "height": 1080}
        #     )

        else:
            raise ValueError(f"Unsupported browser: {self.browser_name}")

        self.page = self.context.new_page()
        return self.page

    def open_url(self, url: str) -> None:
        """Navigates to the specified URL and waits for page load."""
        if not self.page:
            raise RuntimeError("Browser is not launched. Call launch_maximized() first.")
        print(f"[{self.browser_name.upper()}] Opening {url}...")
        self.page.goto(url, wait_until="domcontentloaded")
        # Wait for the OrangeHRM login input to ensure the JS app finishes rendering
        self.page.wait_for_selector("input[name='username']")
        print(f"[{self.browser_name.upper()}] Loaded title: {self.page.title()}")

    def close(self) -> None:
        """Closes the browser and cleans up resources."""
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        print(f"[{self.browser_name.upper()}] Closed.\n")
