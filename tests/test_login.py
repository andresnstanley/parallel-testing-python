

import pytest
import json
from pathlib import Path
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def load_test_data(path: str):
    data_file = Path(__file__).parent.parent / path
    with open(data_file, 'r') as f:
        return json.load(f)


@pytest.mark.parametrize("test_data", load_test_data('data/login_data.json'))
def test_login_scenarios(page: Page, test_data: dict):

    login_page = LoginPage(page)
    username = test_data["username"]
    password = test_data["password"]
    expected_message = test_data["expected_message"]

    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login_button()


    login_page.flash_message.wait_for(timeout=5000)


    expect(login_page.flash_message).to_contain_text(expected_message)
