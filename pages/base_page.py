from playwright.sync_api import Page


class BasePage:
    """Base class for all page objects."""

    def __init__(self, page: Page):
        self.page = page

    def wait_for_load(self):
        self.page.wait_for_load_state("networkidle")
