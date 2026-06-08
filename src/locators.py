from selenium.webdriver.common.by import By

class MainPageLocators:
    BUTTON_LOGIN_AND_REGISTRATION = By.XPATH, ".//button[text()='Вход и регистрация']"
    BUTTON_PLACE_AD = By.XPATH, ".//button[text()='Разместить объявление']"
    MODAL_AUTHORIZATION_WINDOW = By.XPATH, ".//h1[text()='Чтобы разместить объявление, авторизуйтесь']"

class LoginPageLocators:
    LOGIN_INPUT_EMAIL = By.NAME, "email"
    LOGIN_INPUT_PASSWORD = By.NAME, "password"
    BUTTON_LOGIN = By.XPATH, ".//button[text()='Войти']"
    BUTTON_NOT_ACCOUNT = By.XPATH, ".//button[text()='Нет аккаунта']"

class RegistrationPageLocators:
    REGISTRATION_INPUT_EMAIL = By.NAME, "email"
    REGISTRATION_INPUT_PASSWORD = By.NAME, "password"
    REGISTRATION_INPUT_REPEAT_PASSWORD = By.NAME, "submitPassword"
    BUTTON_CREATE_ACCOUNT = By.XPATH, ".//button[text()='Создать аккаунт']"
    REGISTRATION_INPUT_EMAIL_MISTAKE = By.XPATH, "//span[contains(text(), 'Ошибка') or text()='Ошибка']"


class MainPageLoginLocators:
    NAME_PROFILE = By.CSS_SELECTOR, ".profileText.name"
    BUTTON_PROFILE = By.CLASS_NAME, "circleSmall"
    USER_AVATAR = By.CSS_SELECTOR, "svg.svgSmall"
    BUTTON_LOGOUT = By.XPATH, ".//button[text()='Выйти']"

class AdvertisementLocators:
    PLACE_ADD_NAME_ADVERTISEMENT = By.NAME, "name"
    PLACE_ADD_PRODUCT_DESCRIPTION = By.CSS_SELECTOR, "textarea[name='description']"
    PLACE_ADD_PRICE = By.NAME, "price"
    DROPDOWN_ARROW = By.XPATH, "//button[contains(@class,'dropDownMenu_arrowDown')]"
    CHOOSING_AD_CITY = By.XPATH, "//button[.//span[text()='Москва']]"
    CATEGORY_OPTION = By.XPATH, "//button[.//span[text()='Авто']]"
    RADIO_NEW = By.XPATH, "//label[text()='Новый']"
    RADIO_USED = By.XPATH, "//label[text()='Б/У']"
    BUTTON_PUBLISH_AD = By.XPATH, ".//button[text()='Опубликовать']"

class AdvertisementProfileLocators:
    CITY_PROFILE_AD = By.XPATH, "//h2[contains(text(),'test_name')]"
    NAME_PROFILE_AD = By.XPATH, "//h2[contains(text(),'test_name')]"
