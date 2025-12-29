
import pytest
from pathlib import Path
import json
from pytest_bdd import given, when, then, parsers

# Load test data once (CI-safe)
BASE_DIR = Path(__file__).resolve().parents[1]  # steps -> newProject
credentials_path = BASE_DIR / "projectCredentials.json"

with open(credentials_path) as f:
    test_data = json.load(f)
    valid_credentials = test_data["valid"]


@given("the user is on the login page")
def login_page(login_page_ready):
    # navigation already handled by fixture
    return login_page_ready


@when(parsers.parse('the user logs in with username {username} and password {password}'))
def login_with_invalid_credentials(login_page_ready, username, password):
    login_page_ready.login(username, password)


@when("the user logs in with valid credentials")
def login_with_valid_credentials(login_page_ready):
    login_page_ready.login(
        valid_credentials["username"],
        valid_credentials["password"]
    )

@then(parsers.parse('an error message {message} should be displayed'))
def verify_login_failed(login_page_ready, message):
    login_page_ready.assert_login_fail(message)


@then("the user should be logged in successfully")
def verify_login_success(login_page_ready):
    login_page_ready.assert_login_success(valid_credentials["message"])


@then("the user should be redirected to the dashboard")
def verify_dashboard_redirection(login_page_ready):
    login_page_ready.assert_correct_url()
