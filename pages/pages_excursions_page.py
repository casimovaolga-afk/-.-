from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ExcursionsPage(BasePage):
    FILTER_AGE_GROUP = (By.ID, "age-filter")
    APPLY_FILTER = (By.ID, "apply-filter")
    CALCULATOR_INPUT = (By.ID, "calculator-input")
    CALCULATOR_PRICE = (By.ID, "calculator-price")

    def apply_age_filter(self, value):
        self.click(self.FILTER_AGE_GROUP)
        self.input_text(self.FILTER_AGE_GROUP, value)
        self.click(self.APPLY_FILTER)

    def set_calculator_value(self, count):
        self.input_text(self.CALCULATOR_INPUT, str(count))

    def get_calculated_price(self):
        return self.get_text(self.CALCULATOR_PRICE)
