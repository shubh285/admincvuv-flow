from typing import Generator
import os
import pytest
from playwright.sync_api import Playwright, sync_playwright, Browser, BrowserContext, Page

@pytest.fixture(scope='session')
def playwright_instance() -> Generator[Playwright, None, None]:
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope='session')
def browser(playwright_instance: Playwright) -> Generator[Browser, None, None]:
    browser_name = os.getenv('BROWSER', 'chromium')
    headless = os.getenv('HEADLESS', '1') == '1'
    launch_fn = getattr(playwright_instance, browser_name)
    browser = launch_fn.launch(headless=headless)
    yield browser
    browser.close()

@pytest.fixture(scope='function')
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture(scope='function')
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    yield page
    page.close()
