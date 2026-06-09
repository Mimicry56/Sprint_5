from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.locators import MainPageLocators
from src.locators import MainPageLoginLocators
from src.helper import LoginUser

class TestLogout:

    def test_logout_user(self, driver):

        login_helper = LoginUser()
        login_helper.login_user(driver)                                     

        profile_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(MainPageLoginLocators.BUTTON_PROFILE))
        profile_button.click()

        driver.find_element(*MainPageLoginLocators.BUTTON_LOGOUT).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.BUTTON_LOGIN_AND_REGISTRATION)).is_displayed()
