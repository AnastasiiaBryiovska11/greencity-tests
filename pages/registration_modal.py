from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class RegistrationModal(BasePage):
    email_input_locator = (By.ID, "email")
    first_name_input_locator = (By.ID, "firstName")
    password_input_locator = (By.ID, "password")
    repeat_password_input_locator = (By.ID, "repeatPassword")
    submit_button_locator = (By.XPATH, "//button[@class='greenStyle']")
    error_message_locator = (By.CSS_SELECTOR, ".error-message-show")
    close_button_locator = (By.XPATH, "//img[@alt='close button']")

    def fill_form(self, email, first_name, password, repeat_password):
        self.type_text(self.email_input_locator, email)
        self.type_text(self.first_name_input_locator, first_name)
        self.type_text(self.password_input_locator, password)
        self.type_text(self.repeat_password_input_locator, repeat_password)

    def submit(self):
        button = self.wait_visible(self.submit_button_locator)
        assert button.is_displayed(), "Sign up button is not displayed"
        button.click()

    def register(self, email, first_name, password, repeat_password):
        self.fill_form(email, first_name, password, repeat_password)
        self.submit()

    def get_error_message_text(self, timeout=10):
        try:
            error_message = self.wait_visible(self.error_message_locator)
            return error_message.text
        except TimeoutException:
            return None

    def close(self):
        close_button = self.wait_visible(self.close_button_locator)
        assert close_button.is_displayed(), "Close button is not displayed"
        close_button.click()
