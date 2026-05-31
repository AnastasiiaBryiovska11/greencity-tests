import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.pages.base_page import BasePage


class CreateEventPage(BasePage):
    TITLE_INPUT = (By.CSS_SELECTOR, "input[formcontrolname='title']")
    DURATION_SELECT = (By.CSS_SELECTOR, "mat-select[formcontrolname='duration']")
    ONE_DAY_OPTION = (By.XPATH, "//span[normalize-space()='1 день']")
    SOCIAL_TYPE_OPTION = (By.XPATH, "//span[normalize-space()='Соціальний']")
    INVITE_SELECT = (By.XPATH, "//mat-label[normalize-space()='Запросити']")
    FRIENDS_OPTION = (By.XPATH, "//span[normalize-space()='Друзів']")
    DESCRIPTION_EDITOR = (By.CSS_SELECTOR, ".ql-editor")
    START_TIME_INPUT = (By.CSS_SELECTOR, "input[formcontrolname='startTime']")
    MAT_OPTIONS = (By.CSS_SELECTOR, "mat-option")
    FINISH_TIME_INPUT = (By.CSS_SELECTOR, "input[formcontrolname='finishTime']")
    ONLINE_PLACE = (By.XPATH, "//label[normalize-space()='Онлайн']")
    ONLINE_LINK_INPUT = (
        By.XPATH,
        "//mat-label[contains(text(),'Додайте посилання')]/ancestor::mat-form-field//input",
    )
    PUBLISH_BUTTON = (By.CSS_SELECTOR, ".primary-global-button.submit-buttons")

    @allure.step("Fill online social event form")
    def fill_online_social_event_form(self, title, description, finish_time, link):
        self.enter_title(title)
        #self.choose_one_day_duration()
        self.choose_social_type()
        self.invite_friends()
        self.enter_description(description)
        self.choose_first_start_time_option()
        self.enter_finish_time(finish_time)
        self.choose_online_place(link)

    @allure.step("Create online social event")
    def create_online_social_event(self, title, description, finish_time, link):
        self.fill_online_social_event_form(
            title,
            description,
            finish_time,
            link
        )
        self.publish()

    def enter_title(self, title):
        self.type_text(self.TITLE_INPUT, title)

    def choose_one_day_duration(self):
        self.click(self.DURATION_SELECT)
        self.click_with_js(self.ONE_DAY_OPTION)

    def choose_social_type(self):
        self.click_with_js(self.SOCIAL_TYPE_OPTION)

    def invite_friends(self):
        self.click(self.INVITE_SELECT)
        self.click(self.FRIENDS_OPTION)

    def enter_description(self, text):
        editor = self.wait_visible(self.DESCRIPTION_EDITOR)
        editor.send_keys(text)

    def choose_first_start_time_option(self):
        self.click(self.START_TIME_INPUT)
        options = self.wait.until(
            EC.presence_of_all_elements_located(self.MAT_OPTIONS)
        )
        options[0].click()

    def enter_finish_time(self, time_value):
        self.type_text(self.FINISH_TIME_INPUT, time_value)

    def choose_online_place(self, link):
        self.click(self.ONLINE_PLACE)
        self.type_text(self.ONLINE_LINK_INPUT, link)

    def publish(self):
        self.click(self.PUBLISH_BUTTON)