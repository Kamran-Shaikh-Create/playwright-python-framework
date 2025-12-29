import json

import pytest

from automation.newProject.pages.MainPage import MainPage

with open('automation/newProject/projectCredentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    valid_credentials = test_data['valid']
    invalid_credentials = test_data['invalid']

@pytest.mark.negative
@pytest.mark.parametrize('invalid', invalid_credentials)
def test_login_page_with_incorrect_username_or_password(page, invalid, login_page_ready):

    username = invalid['username']
    password = invalid['password']
    message = invalid['message']

    login_page_ready.login(username, password)
    login_page_ready.assert_login_fail(message)

@pytest.mark.positive
def test_login_page_with_correct_username_and_password(page, login_page_ready):

    username = valid_credentials['username']
    password = valid_credentials['password']
    message = valid_credentials['message']

    login_page_ready.login(username, password)
    login_page_ready.assert_login_success(message)
    login_page_ready.assert_correct_url()

