from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class InboxPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.inbox_indicator = page.locator("#messagelist, .mailboxlist")
        self.compose_button  = page.locator('a[href="/?_task=mail&_action=compose"]').first

    def wait_for_inbox(self):
        expect(self.inbox_indicator).to_be_attached(timeout=15_000)

    def open_compose(self):
        from pages.compose_page import ComposePage
        self.compose_button.click()
        return ComposePage(self.page)
    
    def open_sent_folder(self):
        from pages.sent_page import SentPage
        self.page.locator('a[rel="Sent"]').click()
        self.page.wait_for_timeout(1_000)
        return SentPage(self.page)