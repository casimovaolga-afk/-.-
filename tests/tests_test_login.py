import pytest
from selenium import webdriver
from pages.login_page import LoginPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login_invalid(driver):
    driver.get("https://excursium.com/login")
    login_page = LoginPage(driver)
    login_page.login("test@example.com", "wrongpassword")
    assert "Пароль должен содержать больше 5 символов" in login_page.get_error_message()
