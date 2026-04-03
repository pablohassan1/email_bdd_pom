from pathlib import Path

import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from pages.login_page import LoginPage
from pages.inbox_page import InboxPage
from pages.compose_page import ComposePage
from pages.sent_page import SentPage

scenarios("features/send_email.feature")

ATTACHMENTS_DIR = Path(__file__).parent.parent / "attachments"


@given("I am on the Roundcube login page")
def open_login_page(login_page: LoginPage):
    login_page.open()
    print("\n✅ Opened Roundcube login page")


@when(parsers.parse('I log in with username "{username}" and password "{password}"'))
def log_in(login_page: LoginPage, username: str, password: str):
    login_page.login(username, password)
    print(f"✅ Logged in as {username}")


@then("I should see the inbox")
def see_inbox(inbox_page: InboxPage):
    inbox_page.wait_for_inbox()
    print("✅ Inbox is visible")


@when("I open the compose window")
def open_compose(inbox_page: InboxPage):
    inbox_page.open_compose()
    print("✅ Compose window opened")


@when(parsers.parse('I fill in the recipient "{recipient}"'))
def fill_recipient(compose_page: ComposePage, recipient: str):
    compose_page.wait_for_compose()
    compose_page.fill_recipient(recipient)
    print(f"✅ Recipient: {recipient}")


@when("I fill in the subject with a unique value")
def fill_unique_subject(compose_page: ComposePage, unique_subject: str):
    compose_page.fill_subject(unique_subject)
    print(f"✅ Subject: {unique_subject}")


@when(parsers.parse('I fill in the body "{body}"'))
def fill_body(compose_page: ComposePage, body: str):
    compose_page.fill_body(body)
    print("✅ Body filled in")


@when(parsers.parse('I attach the file "{filename}"'))
def attach_file(compose_page: ComposePage, filename: str):
    compose_page.attach_file(ATTACHMENTS_DIR / filename)
    print(f"✅ Attached: {filename}")


@when("I send the email")
def send_email(compose_page: ComposePage):
    compose_page.send()
    print("✅ Email sent")


@then("the email should be sent successfully")
def verify_sent(compose_page: ComposePage):
    assert compose_page.is_sent(), "Email was not sent — still on compose page"
    print("✅ Email sent successfully")


@when("I open the Sent folder")
def open_sent_folder(inbox_page: InboxPage):
    inbox_page.open_sent_folder()
    print("✅ Sent folder opened")


@then("the email should appear in the Sent folder")
def verify_in_sent(sent_page: SentPage, unique_subject: str):
    sent_page.verify_email_subject(unique_subject)
    print(f"🎉 Email '{unique_subject}' found in Sent folder!")