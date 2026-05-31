import allure
from selenium.webdriver.common.by import By

from src.pages.base_page import BasePage


class SignInModal(BasePage):
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.XPATH, "//button[@class='greenStyle']")

    @allure.step("Login with email: {email}")
    def login(self, email: str, password: str):
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        assert self.wait_visible(self.SUBMIT_BUTTON).is_displayed(), "Sign in button is not displayed"
        self.click(self.SUBMIT_BUTTON)
