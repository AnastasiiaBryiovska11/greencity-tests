import allure
from selenium.webdriver.common.by import By

from src.components.base_component import BaseComponent


class FilterPanel(BaseComponent):
    TIME_FILTER = (By.XPATH, "//mat-label[normalize-space()='Час події']")
    FUTURE_OPTION = (By.XPATH, "//span[normalize-space()='Майбутні']/span")
    PAST_OPTION = (By.XPATH, "//span[normalize-space()='Завершені']/span")
    CLEAR_BUTTON = (By.XPATH, "//button[normalize-space()='Очистити']")
    WHERE_FILTER = (By.XPATH, "//mat-label[normalize-space()='Де?']")
    STATUS_FILTER = (By.XPATH, "//mat-label[normalize-space()='Статус']")
    TYPE_FILTER = (By.XPATH, "//mat-label[normalize-space()='Тип події']")
    ALL_TYPES_OPTION = (By.XPATH, "//span[normalize-space()='Всі типи']")

    @allure.step("Select future and past event time filters")
    def choose_future_and_past_events(self):
        self.click(self.TIME_FILTER)
        self.click(self.FUTURE_OPTION)
        self.click(self.PAST_OPTION)

    @allure.step("Clear filters")
    def clear_filters(self):
        self.click(self.CLEAR_BUTTON)

    @allure.step("Open where filter")
    def open_where_filter(self):
        self.click(self.WHERE_FILTER)

    @allure.step("Open status filter")
    def open_status_filter(self):
        self.click(self.STATUS_FILTER)

    @allure.step("Select all event types")
    def choose_all_event_types(self):
        self.click(self.TYPE_FILTER)
        self.click(self.ALL_TYPES_OPTION)
