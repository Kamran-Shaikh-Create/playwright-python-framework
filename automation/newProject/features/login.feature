Feature: Login functionality
  As a registered user
  I want to log in
  So that I can access the application

  Background:
    Given the user is on the login page

  Scenario Outline: Login with invalid credentials
    When the user logs in with username <username> and password <password>
    Then an error message <message> should be displayed

    Examples:
      | username | password     | message                     |
      | student  | wrongpass    | Your password is invalid!   |
      | wrong    | password123  | Your username is invalid!   |
      | wrong    | wrong        | Your username is invalid!   |

  Scenario: Login with valid credentials
    When the user logs in with valid credentials
    Then the user should be logged in successfully
    And the user should be redirected to the dashboard
