import allure
from selenium.webdriver.common.by import By

from src.components.base_component import BaseComponent
from src.pages.registration_modal import RegistrationModal
from src.pages.sign_in_modal import SignInModal


class Header(BaseComponent):
    SIGN_IN_BUTTON = (By.CSS_SELECTOR, ".header_navigation-menu-right-list > .header_sign-in-link")
    SIGN_UP_BUTTON = (By.CSS_SELECTOR, ".header_sign-up-link > .header_sign-up-btn")
    EVENTS_LINK = (By.XPATH, "//a[contains(text(), 'Події') or contains(text(), 'Events')]")

    @allure.step("Open sign in modal")
    def open_sign_in_modal(self) -> SignInModal:
        self.click(self.SIGN_IN_BUTTON)
        return SignInModal(self.driver)

    @allure.step("Open sign up modal")
    def open_sign_up_modal(self) -> RegistrationModal:
        self.click(self.SIGN_UP_BUTTON)
        return RegistrationModal(self.driver)

    @allure.step("Navigate to Events page")
    def navigate_to_events(self):
        self.click(self.EVENTS_LINK)
        from src.pages.events_page import EventsPage
        return EventsPage(self.driver)
