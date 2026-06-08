from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.locators import MainPageLocators
from src.locators import LoginPageLocators
from src.locators import MainPageLoginLocators
from src.data import EMAIL_EXIST_USER, PASSWORD

class TestLogin:

    def test_login_user(self, driver):

        driver.find_element(*MainPageLocators.BUTTON_LOGIN_AND_REGISTRATION).click()
        email_field = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(LoginPageLocators.LOGIN_INPUT_EMAIL))
        email_field.click()
        email_field.send_keys(EMAIL_EXIST_USER)

        password_field = driver.find_element(*LoginPageLocators.LOGIN_INPUT_PASSWORD)
        password_field.send_keys(PASSWORD)

        login_btn = driver.find_element(*LoginPageLocators.BUTTON_LOGIN)
        login_btn.click()

        assert driver.current_url == 'https://qa-desk.education-services.ru/login'

        avatar = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLoginLocators.USER_AVATAR))
        assert avatar.is_displayed()

        profile_name = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLoginLocators.NAME_PROFILE))
        assert profile_name.text == 'User.'
