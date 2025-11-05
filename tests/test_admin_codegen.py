import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://test-menumitra-admin-v2.netlify.app/")
    page.get_by_role("textbox", name="Enter your mobile number").click()
    page.get_by_role("textbox", name="Enter your mobile number").fill("9999999999")
    send_otp = page.get_by_role("button", name="Send OTP")
    expect(send_otp).to_be_enabled()
    send_otp.click()
    page.get_by_role("textbox").nth(1).fill("1")
    page.get_by_role("textbox").nth(2).fill("2")
    page.get_by_role("textbox").nth(3).fill("3")
    page.get_by_role("textbox").nth(4).fill("4")
    page.get_by_role("main").get_by_role("link", name="Admins").click()
    page.get_by_role("button", name="Create").click()
    page.get_by_role("textbox", name="Enter admin name").click()
    page.get_by_role("textbox", name="Enter admin name").fill("sfdgdfhfg")
    page.get_by_role("textbox", name="Enter mobile number").click()
    page.get_by_role("textbox", name="Enter mobile number").fill("9768687568")
    page.get_by_role("textbox", name="Enter email address").click()
    page.get_by_role("textbox", name="Enter email address").fill("sdfgdfgd@gmail.com")
    page.get_by_role("textbox", name="Enter password").click()
    page.get_by_role("textbox", name="Enter password").fill("1234")
    page.get_by_role("button", name="Create").click()

    # ---------------------
    context.close()
    browser.close()


# This code should only run when the file is executed directly, not during pytest collection
if __name__ == "__main__":
    with sync_playwright() as playwright:
        run(playwright)
