import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://test-menumitra-admin-v2.netlify.app/")
    page.get_by_role("row", name="subs testing 8555555557 1").get_by_role("button").first.click()
    page.get_by_role("button", name="Edit").click()
    page.locator("select[name=\"is_active\"]").select_option("0")
    page.get_by_role("button", name="Save").click()
    page.get_by_role("button", name="Back").click()
    page.get_by_role("row", name="subs testing 8555555557 1").get_by_role("button").first.click()
    page.get_by_role("button", name="Back").click()
    page.get_by_role("button", name="Back").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
