from tests.pages.base_page import BasePage

class GoogleHomePage(BasePage):
    url = 'https://www.google.com'

    def search_box_selector(self) -> str:
        return 'textarea[name="q"]'

    def goto_home(self):
        self.goto(self.url)

    def search(self, query: str):
        self.page.fill(self.search_box_selector(), query)
        self.page.keyboard.press('Enter')

