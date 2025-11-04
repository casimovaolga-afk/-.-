import pytest
from selenium import webdriver
from pages.excursions_page import ExcursionsPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_age_filter(driver):
    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    excursions = ExcursionsPage(driver)
    excursions.apply_age_filter("1-4 класс")
    # Можно добавить проверку конкретных элементов на странице

def test_calculator(driver):
    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    excursions = ExcursionsPage(driver)
    excursions.set_calculator_value(10)
    price = excursions.get_calculated_price()
    assert price != ""
