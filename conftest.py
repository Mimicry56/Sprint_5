import pytest
import random
import string
from src import config

from selenium import webdriver

@pytest.fixture(scope='function')
def driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(*config.BROWSER_WINDOW_SIZE)
    driver.get(config.URL)
    yield driver
    driver.quit()

@pytest.fixture
def unique_email():
    random_string = ''.join(random.choices(string.ascii_lowercase, k=8))
    email = f"test_{random_string}@example.com"
    return email

@pytest.fixture
def invalid_email():
    random_string = ''.join(random.choices(string.ascii_lowercase, k=8))
    email = f"test_{random_string}.examplecom"
    return email
