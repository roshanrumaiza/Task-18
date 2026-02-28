#used Python BDD behave framework and scenario outline to test the login functionality zen portal
Feature:Login functionality

  Scenario Outline:login with valid and invalid credentials to the zen portal
    Given I open the login page
    When I enter the "<username>" and "<password>"
    And I click on the login button
    Then I should see the "<expected result>"

    Examples:

   | username | password |expected result|
   | rosharumaiza@gmail.com | Ammhal@123* | homepage |
   | rosha                  | Ammhal@123 | error message |




