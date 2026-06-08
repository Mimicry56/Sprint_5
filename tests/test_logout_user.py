from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.locators import MainPageLocators
from src.locators import MainPageLoginLocators
from src.helper import LoginUser

class TestLogout:

    def test_logout_user(self, driver):

        login_helper = LoginUser()
        login_helper.login_user(driver)

        avatar = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLoginLocators.USER_AVATAR))
        assert avatar.is_displayed()

        profile_name = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLoginLocators.NAME_PROFILE))
        assert profile_name.text == 'User.'

        driver.find_element(*MainPageLoginLocators.BUTTON_LOGOUT).click()
        WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(MainPageLoginLocators.USER_AVATAR))

        login_and_registration_btn = driver.find_element(*MainPageLocators.BUTTON_LOGIN_AND_REGISTRATION)
        assert login_and_registration_btn.is_displayed()
