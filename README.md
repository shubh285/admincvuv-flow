# Python Playwright Test Framework

## Quickstart

```bash
cd '/home/shekru/Desktop/adminCVUV flow'
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -U playwright pytest pytest-xdist pytest-html pytest-base-url python-dotenv
python -m playwright install chromium firefox webkit
HEADLESS=1 pytest -q
```

## Useful env vars
- BROWSER: chromium | firefox | webkit (default chromium)
- HEADLESS: 1 to run headless (default 1); set to 0 for headed

## Structure
- tests/ - tests, fixtures, helpers, pages
- pytest.ini - pytest config and markers
- reports/ - HTML reports

## HTML report
After a run, open `reports/report.html`.
