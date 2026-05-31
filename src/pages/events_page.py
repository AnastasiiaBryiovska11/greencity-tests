import allure
from selenium.webdriver.common.by import By

from src.components.filter_panel import FilterPanel
from src.pages.base_page import BasePage
from src.pages.create_event_page import CreateEventPage


class EventsPage(BasePage):
    CREATE_EVENT_BUTTON = (By.CSS_SELECTOR, "button.secondary-global-button.m-btn")

    def __init__(self, driver, timeout: int = 15):
        super().__init__(driver, timeout)
        self.filters = FilterPanel(driver, timeout=timeout)

    @allure.step("Open create event form")
    def open_create_event_form(self) -> CreateEventPage:
        self.click(self.CREATE_EVENT_BUTTON)
        return CreateEventPage(self.driver)

    @allure.step("Check event filters")
    def check_event_filters(self):
        self.filters.choose_future_and_past_events()
        self.click_body()
        self.filters.clear_filters()
        self.filters.open_where_filter()
        self.click_body()
        self.filters.open_status_filter()
        self.click_body()
        self.filters.choose_all_event_types()
        self.click_body()
