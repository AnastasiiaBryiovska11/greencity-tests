from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CreateEventPage(BasePage):
    title_input_locator = (By.CSS_SELECTOR, "input[formcontrolname='title']")
    duration_select_locator = (By.CSS_SELECTOR, "mat-select[formcontrolname='duration']")
    one_day_option_locator = (By.XPATH, "//span[text() = ' 1 день ']")
    social_type_option_locator = (By.XPATH, "//span[text() = ' Соціальний ']")
    invite_select_locator = (By.XPATH, "//mat-label[normalize-space()='Запросити']")
    friends_option_locator = (By.XPATH, "//span[normalize-space()='Друзів']")
    description_editor_locator = (By.CSS_SELECTOR, ".ql-editor")
    start_time_input_locator = (By.CSS_SELECTOR, "input[formcontrolname='startTime']")
    mat_options_locator = (By.CSS_SELECTOR, "mat-option")
    finish_time_input_locator = (By.CSS_SELECTOR, "input[formcontrolname='finishTime']")
    online_place_locator = (By.XPATH, "//label[text()=' Онлайн ']")
    online_link_input_locator = (
        By.XPATH,
        "//mat-label[contains(text(),'Додайте посилання')]/ancestor::mat-form-field//input"
    )
    publish_button_locator = (By.CSS_SELECTOR, ".primary-global-button.submit-buttons")

    def enter_title(self, title):
        self.type_text(self.title_input_locator, title)

    def choose_one_day_duration(self):
        self.click(self.duration_select_locator)
        self.click(self.one_day_option_locator)

    def choose_social_type(self):
        self.click(self.social_type_option_locator)

    def invite_friends(self):
        self.click(self.invite_select_locator)
        self.click(self.friends_option_locator)

    def enter_description(self, text):
        editor = self.wait_clickable(self.description_editor_locator)
        editor.click()
        editor.send_keys(text)

    def choose_first_start_time_option(self):
        self.click_with_js(self.start_time_input_locator)
        options = self.wait.until(EC.presence_of_all_elements_located(self.mat_options_locator))
        options[0].click()

    def enter_finish_time(self, time_value):
        finish_time = self.wait_visible(self.finish_time_input_locator)
        self.driver.execute_script("arguments[0].click();", finish_time)
        finish_time.clear()
        finish_time.send_keys(time_value)

    def choose_online_place(self, link):
        self.click(self.online_place_locator)
        self.type_text(self.online_link_input_locator, link)

    def publish(self):
        self.click(self.publish_button_locator)

    def create_online_social_event(self, title, description, finish_time, link):
        self.enter_title(title)
        self.choose_one_day_duration()
        self.choose_social_type()
        self.invite_friends()
        self.enter_description(description)
        self.choose_first_start_time_option()
        self.enter_finish_time(finish_time)
        self.choose_online_place(link)
        self.publish()
