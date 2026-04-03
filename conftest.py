import uuid
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": False,
        "slow_mo": 300,
    }


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 800},
    }


@pytest.fixture
def unique_subject():
    return f"Test email {uuid.uuid4().hex[:8]}"


@pytest.fixture
def login_page(page):
    from pages.login_page import LoginPage
    return LoginPage(page)


@pytest.fixture
def inbox_page(page):
    from pages.inbox_page import InboxPage
    return InboxPage(page)


@pytest.fixture
def compose_page(page):
    from pages.compose_page import ComposePage
    return ComposePage(page)


@pytest.fixture
def sent_page(page):
    from pages.sent_page import SentPage
    return SentPage(page)