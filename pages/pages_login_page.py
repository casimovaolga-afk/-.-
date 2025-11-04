from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    INPUT_EMAIL = (By.ID, "email")
    INPUT_PASSWORD = (By.ID, "password")
    BUTTON_LOGIN = (By.XPATH, "//button[text()='Войти']")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")

    def login(self, email, password):
        self.input_text(self.INPUT_EMAIL, email)
        self.input_text(self.INPUT_PASSWORD, password)
        self.click(self.BUTTON_LOGIN)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
