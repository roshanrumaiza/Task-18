from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# defining the steps

@given(u'I open the login page')
def step_impl(context):
    context.driver=webdriver.Chrome()
    context.driver.get("https://v2.zenclass.in/login")


@when(u'I enter the "rosharumaiza@gmail.com" and "Ammhal@123*"')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//input[@type='text']").send_keys('rosharumaiza@gmail.com')
    context.driver.find_element(By.XPATH,"//input[@type='password']").send_keys('Ammhal@123*')

@when(u'I enter the "rosha" and "Ammhal@123"')
def step_impl(context):
    context.driver.find_element(By.XPATH, "//input[@type='text']").send_keys('rosha')
    context.driver.find_element(By.XPATH, "//input[@type='password']").send_keys('Ammhal@123*')

@when(u'I click on the login button')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//button[@type='submit']").click()

@then(u'I should see the "homepage"')
def step_impl(context):
    wait=WebDriverWait(context.driver,10)
    wait.until(EC.url_contains('dashboard'))
    assert 'dashboard' in context.driver.current_url.lower()
    context.driver.quit()

@then(u'I should see the "error message"')
def step_impl(context):
    error_msg=context.driver.find_element(By.XPATH,"//p[text()='*Incorrect email!']").text
    assert '*Incorrect email!' in error_msg
    context.driver.quit()

@then(u'I should see the username and password input box')
def step_impl(context):
    assert context.driver.find_element(By.XPATH,"//input[@type='text']").is_displayed(),'The username field is not visible'
    assert context.driver.find_element(By.XPATH,"//input[@type='password']").is_displayed(),'The password field is not visible'


@then(u'I should see the submit button')
def step_impl(context):
    assert context.driver.find_element(By.XPATH,"//button[@type='submit']").is_displayed,'Submit button is not displayed'


@then(u'submit button should be enabled')
def step_impl(context):
    assert context.driver.find_element(By.XPATH,"//button[@type='submit']").is_enabled,'Submit button is not enabled'




@given(u'I enter the valid username and password')
def step_impl(context):
    context.driver.find_element(By.XPATH, "//input[@type='text']").send_keys('rosharumaiza@gmail.com')
    context.driver.find_element(By.XPATH, "//input[@type='password']").send_keys('Ammhal@123*')


@given(u'I click on the login button')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//button[@type='submit']").click()
    time.sleep(2)

@when(u'I close the pop up box')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//button[@class='custom-close-button']").click()


@when(u'I click on the profile menu')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//div[@class='profile-click-icon-div']").click()


@when(u'I click on the logout option')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//div[text()='Log out']").click()


@then(u'I should be redirected to login page')
def step_impl(context):
    wait=WebDriverWait(context.driver,10)
    wait.until(EC.url_contains('login'))
    assert 'login' in context.driver.current_url
    context.driver.quit()
