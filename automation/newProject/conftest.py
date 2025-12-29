import json

import pytest
from pytest_playwright.pytest_playwright import page

from automation.newProject.pages.ExceptionsPage import ExceptionsPage
from automation.newProject.pages.MainPage import MainPage

pytest_plugins = ["automation.newProject.steps.login_steps"]


@pytest.fixture
def login_page_ready(page):
    mainPage = MainPage(page)
    mainPage.navigate_to_base_website()
    practicePage = mainPage.navigateToPracticePage()
    return practicePage.navigateToTestLoginPage()

@pytest.fixture(scope="session")
def login_test_data():
    with open('automation/newProject/projectCredentials.json') as f:
        return json.load(f)

@pytest.fixture
def exceptions_page_ready(page):
    mainPage = MainPage(page)
    mainPage.navigate_to_base_website()
    practicePage = mainPage.navigateToPracticePage()
    return practicePage.navigateToTestExceptionsPage()

@pytest.fixture
def exceptions_page(page, exceptions_page_ready):
    return ExceptionsPage(page)
