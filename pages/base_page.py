from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    sign_in_button_locator = (By.CSS_SELECTOR, ".header_navigation-menu-right-list > .header_sign-in-link")
    sign_up_button_locator = (By.CSS_SELECTOR, ".header_sign-up-link > .header_sign-up-btn")
    events_link_locator = (By.XPATH, "//a[contains(text(), 'Події') or contains(text(), 'Events')]")
    body_locator = (By.TAG_NAME, "body")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        return self.driver.find_element(*locator)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        element = self.wait_clickable(locator)
        element.click()
        return element

    def click_with_js(self, locator):
        element = self.wait_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)
        return element

    def type_text(self, locator, text):
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(text)
        return element

    def click_body(self):
        self.find(self.body_locator).click()

    def open_sign_in_modal(self):
        self.click(self.sign_in_button_locator)
        from pages.sign_in_modal import SignInModal
        return SignInModal(self.driver)

    def open_sign_up_modal(self):
        self.click(self.sign_up_button_locator)
        from pages.registration_modal import RegistrationModal
        return RegistrationModal(self.driver)

    def navigate_to_events(self):
        self.click(self.events_link_locator)
        from pages.events_page import EventsPage
        return EventsPage(self.driver)
