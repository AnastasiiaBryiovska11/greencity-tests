import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from src.pages.base_page import BasePage


class RegistrationModal(BasePage):
    EMAIL_INPUT = (By.ID, "email")
    FIRST_NAME_INPUT = (By.ID, "firstName")
    PASSWORD_INPUT = (By.ID, "password")
    REPEAT_PASSWORD_INPUT = (By.ID, "repeatPassword")
    SUBMIT_BUTTON = (By.XPATH, "//button[@class='greenStyle']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message-show")
    CLOSE_BUTTON = (By.XPATH, "//img[@alt='close button']")

    @allure.step("Fill registration form")
    def fill_form(self, email: str, first_name: str, password: str, repeat_password: str):
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.PASSWORD_INPUT, password)
        self.type_text(self.REPEAT_PASSWORD_INPUT, repeat_password)

    @allure.step("Submit registration form")
    def submit(self):
        assert self.wait_visible(self.SUBMIT_BUTTON).is_displayed(), "Sign up button is not displayed"
        self.click(self.SUBMIT_BUTTON)

    @allure.step("Register new user")
    def register(self, email: str, first_name: str, password: str, repeat_password: str):
        self.fill_form(email, first_name, password, repeat_password)
        self.submit()

    def get_error_message_text(self) -> str | None:
        try:
            return self.wait_visible(self.ERROR_MESSAGE).text
        except TimeoutException:
            return None

    @allure.step("Close registration modal")
    def close(self):
        self.click(self.CLOSE_BUTTON)
