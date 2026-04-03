from playwright.sync_api import Page, expect
from pages.base_page import BasePage

ROUNDCUBE_URL = "http://localhost:8081"


class LoginPage(BasePage):
    """Page object for the Roundcube login screen."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.locator('input[name="_user"]')
        self.password_input = page.locator('input[name="_pass"]')
        self.submit_button  = page.locator('button[type="submit"], input[type="submit"]')

    def open(self):
        self.page.goto(ROUNDCUBE_URL)
        self.wait_for_load()
        expect(self.username_input).to_be_visible(timeout=10_000)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.submit_button.click()
