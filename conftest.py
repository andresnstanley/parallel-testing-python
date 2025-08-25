import pytest
from playwright.sync_api import sync_playwright, Page
from utils.config_reader import Config


@pytest.fixture(scope='function')
def page() -> Page:

    with sync_playwright() as p:
        browser_name = Config.BROWSER
        headless_mode = Config.HEADLESS

        if browser_name == 'chromium':
            browser = p.chromium.launch(headless=headless_mode)
        elif browser_name == 'firefox':
            browser = p.firefox.launch(headless=headless_mode)
        elif browser_name == 'webkit':
            browser = p.webkit.launch(headless=headless_mode)
        else:
            raise ValueError(f"Navegador no soportado: {browser_name}")


        new_page = browser.new_page()


        new_page.goto(Config.APP_URL)


        yield new_page


        browser.close()