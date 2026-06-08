from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.locators import MainPageLocators
from src.locators import AdvertisementLocators
from src.locators import MainPageLoginLocators
from src.locators import AdvertisementProfileLocators
from src.helper import LoginUser

class TestCreateAd:

 def test_create_ad_unauthorized_user(self, driver):
        driver.find_element(*MainPageLocators.BUTTON_PLACE_AD).click()
        create_unauthorized_mw = WebDriverWait(driver, 15).until(EC.visibility_of_element_located(MainPageLocators.MODAL_AUTHORIZATION_WINDOW))

        assert 'Чтобы разместить объявление, авторизуйтесь' in create_unauthorized_mw.text


 def test_create_ad_authorized_user(self, driver):
       login_helper = LoginUser()
       login_helper.login_user(driver)

       WebDriverWait(driver, 20).until(EC.visibility_of_element_located(MainPageLoginLocators.USER_AVATAR))
       place_ad_btn = driver.find_element(*MainPageLocators.BUTTON_PLACE_AD)
       place_ad_btn.click()

       ad_name = driver.find_element(*AdvertisementLocators.PLACE_ADD_NAME_ADVERTISEMENT)
       driver.execute_script("arguments[0].scrollIntoView();", ad_name)
       ad_name.send_keys('test_name')
       
       dropdowns = WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located(AdvertisementLocators.DROPDOWN_ARROW))
       dropdown_category = dropdowns[0]
       dropdown_category.click()

       category_option = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AdvertisementLocators.CATEGORY_OPTION))
       category_option.click()

       dropdown_city = dropdowns[1]
       dropdown_city.click()

       city_option = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AdvertisementLocators.CHOOSING_AD_CITY))
       city_option.click()

       radio_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AdvertisementLocators.RADIO_NEW))
       radio_btn.click()

       ad_description = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AdvertisementLocators.PLACE_ADD_PRODUCT_DESCRIPTION))
       ad_description.click()
       ad_description.send_keys('Описание тест')

       ad_price = driver.find_element(*AdvertisementLocators.PLACE_ADD_PRICE)
       ad_price.send_keys(1000)

       btn_create_ad = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AdvertisementLocators.BUTTON_PUBLISH_AD))
       btn_create_ad.click()

       WebDriverWait(driver, 10).until(EC.url_to_be("https://qa-desk.education-services.ru/"))

       profile_user = WebDriverWait(driver, 20).until(EC.element_to_be_clickable(MainPageLoginLocators.BUTTON_PROFILE))
       profile_user.click()

       ad = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AdvertisementProfileLocators.NAME_PROFILE_AD))
       assert "test_name" in ad.text
