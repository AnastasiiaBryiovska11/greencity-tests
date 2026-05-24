from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SignInModal(BasePage):
    email_input_locator = (By.ID, "email")
    password_input_locator = (By.ID, "password")
    submit_button_locator = (By.XPATH, "//button[@class='greenStyle']")

    def enter_email(self, email):
        self.type_text(self.email_input_locator, email)

    def enter_password(self, password):
        self.type_text(self.password_input_locator, password)

    def get_submit_button(self):
        return self.wait_visible(self.submit_button_locator)

    def submit(self):
        self.click(self.submit_button_locator)

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        assert self.get_submit_button().is_displayed(), "Sign in button is not displayed"
        self.submit()
