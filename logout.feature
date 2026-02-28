#testing the logout functionality from the zen portal

Feature:Logout functionality

  Scenario: Logout from the zen portal
    Given I open the login page
    And I enter the valid username and password
    And I click on the login button
    When I close the pop up box
    And I click on the profile menu
    And I click on the logout option
    Then I should be redirected to login page