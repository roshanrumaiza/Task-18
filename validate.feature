#Used python BDD behave framework to validate the login page functionality

Feature:Validate login page functionality

  Background:
    Given I open the login page

  Scenario: validate username and password input box
    Then I should see the username and password input box

  Scenario: Validate the submit button functionality
    Then I should see the submit button
    And submit button should be enabled
