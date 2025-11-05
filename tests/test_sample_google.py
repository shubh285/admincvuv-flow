import pytest

@pytest.mark.e2e
def test_example_domain(page):
    page.goto('https://example.com', wait_until='domcontentloaded')
    page.wait_for_selector('h1:has-text("Example Domain")')
    assert 'Example Domain' in page.title()
