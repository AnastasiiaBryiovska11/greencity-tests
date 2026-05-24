from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class EventsPage(BasePage):
    create_event_button_locator = (By.CSS_SELECTOR, "button.secondary-global-button.m-btn")

    time_filter_locator = (By.XPATH, "//mat-label[normalize-space()='Час події']")
    future_option_locator = (By.XPATH, "//span[normalize-space()='Майбутні']/span")
    past_option_locator = (By.XPATH, "//span[normalize-space()='Завершені']/span")
    clear_button_locator = (By.XPATH, "//button[text()=' Очистити ']")

    where_filter_locator = (By.XPATH, "//mat-label[normalize-space()='Де?']")
    status_filter_locator = (By.XPATH, "//mat-label[normalize-space()='Статус']")
    type_filter_locator = (By.XPATH, "//mat-label[normalize-space()='Тип події']")
    all_types_option_locator = (By.XPATH, "//span[text()=' Всі типи ']")

    def open_create_event_form(self):
        self.click(self.create_event_button_locator)
        from pages.create_event_page import CreateEventPage
        return CreateEventPage(self.driver)

    def open_time_filter(self):
        self.click(self.time_filter_locator)

    def choose_future_events(self):
        self.click(self.future_option_locator)

    def choose_past_events(self):
        self.click(self.past_option_locator)

    def clear_filters(self):
        self.click(self.clear_button_locator)

    def open_where_filter(self):
        self.click(self.where_filter_locator)

    def open_status_filter(self):
        self.click(self.status_filter_locator)

    def open_type_filter(self):
        self.click(self.type_filter_locator)

    def choose_all_types(self):
        self.click(self.all_types_option_locator)

    def check_event_filters(self):
        self.open_time_filter()
        self.choose_future_events()
        self.choose_past_events()
        self.click_body()

        self.clear_filters()

        self.open_where_filter()
        self.click_body()

        self.open_status_filter()
        self.click_body()

        self.open_type_filter()
        self.choose_all_types()
        self.click_body()
