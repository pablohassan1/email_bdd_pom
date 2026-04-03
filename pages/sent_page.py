from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class SentPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    def verify_email_subject(self, subject: str):
        # Find the email in the list by its subject text
        subject_locator = self.page.locator(f'.subject a span:text("{subject}")')
        expect(subject_locator).to_be_visible(timeout=10_000)