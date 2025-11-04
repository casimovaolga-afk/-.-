import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()  # убедись, что chromedriver установлен и в PATH
    driver.maximize_window()
    yield driver
    driver.quit()
