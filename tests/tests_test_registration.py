import pytest
from selenium import webdriver
from pages.landing_page import LandingPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_open_registration(driver):
    driver.get("https://excursium.com/")
    landing = LandingPage(driver)
    landing.open_registration_form()
    # Проверка наличия поля email
    from selenium.webdriver.common.by import By
    assert driver.find_element(By.ID, "email").is_displayed()
