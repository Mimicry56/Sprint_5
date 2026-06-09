import pytest
from src import config

from selenium import webdriver

@pytest.fixture(scope='function')
def driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(*config.BROWSER_WINDOW_SIZE)
    driver.get(config.BASE_URL)
    yield driver
    driver.quit()
