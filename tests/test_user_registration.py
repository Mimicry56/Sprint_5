from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.locators import MainPageLocators
from src.locators import LoginPageLocators
from src.locators import RegistrationPageLocators
from src.locators import MainPageLoginLocators
from src.data import EMAIL_EXIST_USER, PASSWORD
from src.helper import TestData

class TestRegistration:

    def test_user_registration(self, driver):
        driver.find_element(*MainPageLocators.BUTTON_LOGIN_AND_REGISTRATION).click()
        not_account_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.BUTTON_NOT_ACCOUNT))
        not_account_btn.click()
        email_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTRATION_INPUT_EMAIL))
        email = TestData.get_unique_email()
        email_field.send_keys(email)

        password_field = driver.find_element(*RegistrationPageLocators.REGISTRATION_INPUT_PASSWORD)
        password_field.send_keys("123456")

        repeat_password_field = driver.find_element(*RegistrationPageLocators.REGISTRATION_INPUT_REPEAT_PASSWORD)
        repeat_password_field.send_keys("123456")

        create_account_btn = driver.find_element(*RegistrationPageLocators.BUTTON_CREATE_ACCOUNT)
        create_account_btn.click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLoginLocators.USER_AVATAR)).is_displayed()


    def test_registration_with_invalid_email(self, driver):
        driver.find_element(*MainPageLocators.BUTTON_LOGIN_AND_REGISTRATION).click()
        not_account_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.BUTTON_NOT_ACCOUNT))
        not_account_btn.click()
        email_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTRATION_INPUT_EMAIL))
        invalid_email = TestData.get_invalid_email()
        email_field.send_keys(invalid_email)

        create_account_btn = driver.find_element(*RegistrationPageLocators.BUTTON_CREATE_ACCOUNT)
        create_account_btn.click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTRATION_INPUT_EMAIL_MISTAKE)).is_displayed()


    def test_registration_of_an_existing_user(self, driver):
        driver.find_element(*MainPageLocators.BUTTON_LOGIN_AND_REGISTRATION).click()
        not_account_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LoginPageLocators.BUTTON_NOT_ACCOUNT))
        not_account_btn.click()
        email_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTRATION_INPUT_EMAIL))
        email_field.send_keys(EMAIL_EXIST_USER)

        password_field = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.REGISTRATION_INPUT_PASSWORD))
        password_field.send_keys(PASSWORD)

        repeat_password_field = driver.find_element(*RegistrationPageLocators.REGISTRATION_INPUT_REPEAT_PASSWORD)
        repeat_password_field.send_keys(PASSWORD)
        
        create_account_btn = driver.find_element(*RegistrationPageLocators.BUTTON_CREATE_ACCOUNT)
        create_account_btn.click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTRATION_INPUT_EMAIL_MISTAKE)).is_displayed()
        