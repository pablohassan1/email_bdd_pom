from pathlib import Path

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class ComposePage(BasePage):
    """Page object for the Roundcube compose window."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.subject_field  = page.locator("#compose-subject")
        self.to_field       = page.locator('input[role="combobox"]').first
        self.body_field     = page.locator("#composebody")
        self.attach_button  = page.locator('button.attach')

    def wait_for_compose(self):
        expect(self.subject_field).to_be_visible(timeout=10_000)

    def fill_recipient(self, recipient: str):
        self.to_field.click()
        self.to_field.fill(recipient)
        self.to_field.press("Tab")
        self.page.wait_for_timeout(500)

    def fill_subject(self, subject: str):
        self.subject_field.fill(subject)

    def fill_body(self, body: str):
        self.body_field.fill(body.replace("\\n", "\n"))

    def attach_file(self, filepath: Path):
        assert filepath.exists(), f"Attachment not found: {filepath}"
        with self.page.expect_file_chooser() as fc_info:
            self.attach_button.click()
        fc_info.value.set_files(str(filepath))
        self.page.wait_for_timeout(1_500)

    def send(self):
        btn = self.page.locator("a.send.button").first
        btn.evaluate("el => el.click()")
        self.page.wait_for_timeout(3_000)

    def is_sent(self) -> bool:
        return (
            "compose" not in self.page.url
            or self.page.locator(".notice.confirmation").count() > 0
        )
    
    