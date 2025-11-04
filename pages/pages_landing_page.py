from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LandingPage(BasePage):
    BUTTON_EXCURSIONS = (By.LINK_TEXT, "Посмотреть экскурсии")
    BUTTON_CREATE_ACCOUNT = (By.LINK_TEXT, "Создать аккаунт")

    def go_to_excursions(self):
        self.click(self.BUTTON_EXCURSIONS)

    def open_registration_form(self):
        self.click(self.BUTTON_CREATE_ACCOUNT)
